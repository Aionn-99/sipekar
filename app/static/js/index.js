/* Index Page JavaScript */

document.addEventListener('DOMContentLoaded', function() {
    const startBtn = document.getElementById('startBtn');
    const startForm = document.getElementById('startForm');

    if (startBtn) {
        startBtn.addEventListener('click', startConsultation);
    }

    // Redirect to consultation if started
    if (storage.get('consultation_active')) {
        // Recover session if exists
    }
});

function startConsultation() {
    const userName = document.getElementById('userName').value;
    const userEmail = document.getElementById('userEmail').value;

    // Show loading
    const btn = document.getElementById('startBtn');
    btn.disabled = true;
    btn.innerHTML = '<span class="spinner-border spinner-border-sm me-2"></span>Memulai...';

    // Make API call
    fetch('/consultation/start', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({
            user_name: userName || 'Anonymous',
            user_email: userEmail || ''
        })
    })
    .then(response => response.json())
    .then(data => {
        if (data.status === 'success') {
            log('Consultation started', data.session_id);
            storage.set('consultation_active', true);
            storage.set('consultation_id', data.session_id);
            storage.remove('answers');
            storage.remove('phase');
            storage.remove('current_module');
            storage.remove('current_question_idx');
            storage.remove('last_result');
            
            // Redirect to consultation page
            window.location.href = '/consultation';
        } else {
            throw new Error(data.message);
        }
    })
    .catch(error => {
        handleError(error, 'Gagal memulai konsultasi');
        btn.disabled = false;
        btn.innerHTML = 'Mulai Konsultasi';
    });

    // Close modal
    const modal = bootstrap.Modal.getInstance(document.getElementById('startModal'));
    modal.hide();
}
