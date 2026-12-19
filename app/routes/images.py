from flask import (
    Blueprint,
    current_app,
    jsonify,
    render_template,
    request,
)
from celery import group

from celery_app import celery
from app.services.image_service import save_uploaded_image
from app.tasks.image_tasks import blur_image_task


images_bp = Blueprint('images', __name__)


@images_bp.route('/')
def index():
    return render_template('index.html')


@images_bp.route('/blur', methods=['POST'])
def blur_images():
    uploaded_files = request.files.getlist('images')
    recipient = request.form.get('email', '').strip()

    if not uploaded_files:
        return jsonify({'error': 'No images provided'}), 400

    if not recipient:
        return jsonify({'error': 'Email is required'}), 400

    allowed_extensions = current_app.config['ALLOWED_EXTENSIONS']

    for file in uploaded_files:
        if not file.filename:
            return jsonify({'error': 'One or more files have no filename'}), 400

        extension = file.filename.rsplit('.', 1)[-1].lower()

        if '.' not in file.filename or extension not in allowed_extensions:
            return jsonify({'error': 'Unsupported file format'}), 400

    task_group = group(
        blur_image_task.s(save_uploaded_image(file), recipient)
        for file in uploaded_files
    )

    result = task_group.apply_async()
    result.save()

    return jsonify({'group_id': result.id}), 202


@images_bp.route('/status/<group_id>', methods=['GET'])
def get_group_status(group_id):
    result = celery.GroupResult.restore(group_id)

    if not result:
        return jsonify({'error': 'Invalid group_id'}), 404

    total = len(result)
    completed = result.completed_count()
    failed = sum(task.failed() for task in result.results)
    finished = completed + failed
    progress = finished / total if total else 0

    return jsonify({
        'total': total,
        'completed': completed,
        'failed': failed,
        'progress': round(progress * 100, 2),
        'finished': finished == total,
    }), 200