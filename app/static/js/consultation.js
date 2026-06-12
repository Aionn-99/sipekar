/* Consultation Page JavaScript */

let currentModule = 'module_1';
let currentQuestionIdx = -1;
let currentQuestionId = null;
let answers = {};
let totalQuestions = 0;
let consultationId = null;

document.addEventListener('DOMContentLoaded', function() {
    consultationId = storage.get('consultation_id');
    
    if (!consultationId) {
        window.location.href = '/';
        return;
    }

    // Initialize
    initializeConsultation();
});

function initializeConsultation() {
    currentModule = 'module_1';
    currentQuestionIdx = -1;
    answers = storage.get('answers') || {};
    
    loadNextQuestion();
}

function loadNextQuestion() {
    showLoading(true);

    const method = currentModule !== 'module_1' ? 'POST' : 'GET';
    const options = {
        method: method
    };
    
    if (method === 'POST') {
        options.headers = { 'Content-Type': 'application/json' };
        options.body = JSON.stringify({ module: currentModule });
    }

    fetch(`${API_BASE}/next-question`, options)
    .then(response => response.json())
    .then(data => {
        if (data.status === 'success') {
            displayQuestion(data.question);
            totalQuestions = data.question.total;
            showQuestion();
        } else if (data.status === 'module_complete') {
            // Get result for current module
            getModuleResult();
        } else {
            throw new Error(data.message);
        }
    })
    .catch(error => {
        handleError(error, 'Gagal memuat pertanyaan');
        showLoading(false);
    });
}

function displayQuestion(question) {
    document.getElementById('questionText').textContent = question.text;
    
    const helpText = document.getElementById('questionHelp');
    if (question.help_text) {
        helpText.textContent = question.help_text;
        helpText.style.display = 'block';
    } else {
        helpText.style.display = 'none';
    }

    // Generate answer options
    const answersContainer = document.getElementById('answersContainer');
    answersContainer.innerHTML = '';

    const options = ['YA', 'TIDAK', 'BELUM YAKIN'];
    options.forEach((option, idx) => {
        const div = document.createElement('div');
        div.className = 'form-check answer-option';
        
        const input = document.createElement('input');
        input.type = 'radio';
        input.className = 'form-check-input';
        input.name = 'answer';
        input.id = `answer_${idx}`;
        input.value = option;
        
        const checked = answers[question.id] === option;
        if (checked) {
            input.checked = true;
            div.classList.add('selected');
        }
        
        const label = document.createElement('label');
        label.className = 'form-check-label';
        label.htmlFor = `answer_${idx}`;
        label.textContent = option;
        
        input.addEventListener('change', function() {
            selectAnswer(question.id, option, div);
        });

        div.appendChild(input);
        div.appendChild(label);
        answersContainer.appendChild(div);
    });

    // Update progress
    currentQuestionId = question.id;
    currentQuestionIdx = question.order - 1;
    updateProgress(question.order, question.total);

    // Update module label
    document.getElementById('moduleLabel').textContent = 
        currentModule === 'module_1' ? 'MODUL 1: FASE KARIR' : 'MODUL 2: KESIAPAN INCOME';

    showLoading(false);
}

function selectAnswer(questionId, answer, element) {
    answers[questionId] = answer;
    storage.set('answers', answers);

    // Update UI
    document.querySelectorAll('.answer-option').forEach(opt => {
        opt.classList.remove('selected');
    });
    element.classList.add('selected');

    // Enable next button
    document.getElementById('nextBtn').disabled = false;

    // Store answer in backend
    fetch(`${API_BASE}/answer`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
            question_id: questionId,
            answer: answer
        })
    })
    .catch(error => log('Failed to store answer:', error));
}

function updateProgress(current, total) {
    const percent = (current / total) * 100;
    document.getElementById('progressBar').style.width = percent + '%';
    document.getElementById('currentQuestionNum').textContent = current;
    document.getElementById('totalQuestionNum').textContent = total;
}

function syncAnswersToServer() {
    const requests = Object.entries(answers).map(([questionId, answer]) =>
        fetch(`${API_BASE}/answer`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ question_id: questionId, answer })
        })
    );
    return requests.length ? Promise.all(requests) : Promise.resolve();
}

function getModuleResult() {
    showLoading(true);

    syncAnswersToServer()
    .then(() => fetch(`${API_BASE}/get-result`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
            module: currentModule,
            phase: storage.get('phase')
        })
    }))
    .then(response => response.json())
    .then(data => {
        if (data.status === 'success') {
            displayResult(data);
        } else {
            throw new Error(data.message);
        }
    })
    .catch(error => {
        handleError(error, 'Gagal mendapatkan hasil');
        showLoading(false);
    });
}

function displayResult(data) {
    storage.set('last_result', data);
    showLoading(false);

    // Hide question container
    document.getElementById('questionContainer').style.display = 'none';
    document.getElementById('progressContainer').style.display = 'none';

    const resultContainer = document.getElementById('resultContainer');
    const resultContent = document.getElementById('resultContent');
    resultContainer.style.display = 'block';

    let html = '';

    if (data.module === 'module_1') {
        const phase = data.phase || 'Belum terdeteksi';
        const phaseClass = phase.includes('1') ? 'phase-1' : 
                          phase.includes('2') ? 'phase-2' : 'phase-3';
        const diagnosis = data.diagnosis || 'Tidak cukup jawaban untuk menentukan fase. Jawab YA atau TIDAK pada setiap pertanyaan.';
        
        html += `
            <div class="result-box">
                <h3 class="mb-3">Hasil Diagnosis Fase Karir</h3>
                <span class="phase-badge ${phaseClass}">${phase}</span>
                <h4>${diagnosis}</h4>
            </div>
        `;

        if (data.should_continue_to_module_2) {
            html += `
                <div class="alert alert-info">
                    <strong>Langkah Selanjutnya:</strong> Karena kamu berada di Fase 1, sistem akan melakukan analisis lebih mendalam tentang kesiapan income-mu.
                </div>
            `;
            
            if (!resultContent) {
                throw new Error('Elemen hasil tidak ditemukan');
            }

            resultContent.innerHTML = html;
            
            // Store phase and move to module 2
            storage.set('phase', data.phase);
            storage.set('current_module', 'module_2');
            storage.set('current_question_idx', -1);
            
            currentModule = 'module_2';
            currentQuestionIdx = -1;
            
            // Wait then load module 2 questions
            setTimeout(() => {
                resultContainer.style.display = 'none';
                document.getElementById('progressContainer').style.display = 'block';
                document.getElementById('questionContainer').style.display = 'block';
                loadNextQuestion();
            }, 2000);
            
            return;
        }
    }

    if (data.module === 'module_2') {
        const diagnosis = data.diagnosis || 'Tidak cukup jawaban untuk menentukan diagnosis.';
        html += `
            <div class="result-box">
                <h3 class="mb-3">Diagnosis Kesiapan Income Pertama</h3>
                <h4>${diagnosis}</h4>
            </div>
        `;
    }

    html += `
        <div class="recommendation-box">
            <h5 class="mb-3">📋 Rekomendasi Aksi Konkret</h5>
            <div class="recommendation-text" style="line-height: 1.8; white-space: pre-wrap;">
${data.recommendation}
            </div>
        </div>
    `;

    if (data.explanation) {
        html += `
            <details class="mt-4">
                <summary style="cursor: pointer; font-weight: 600; color: var(--primary-color);">
                    📖 Lihat Penjelasan Logika Sistem
                </summary>
                <div class="explanation-box mt-3">
                    <code style="white-space: pre-wrap;">${escapeHtml(data.explanation)}</code>
                </div>
            </details>
        `;
    }

    if (!resultContent) {
        throw new Error('Elemen hasil tidak ditemukan');
    }

    resultContent.innerHTML = html;

    // Setup buttons
    setupResultButtons(data);
}

function setupResultButtons(data) {
    const restartBtn = document.getElementById('restartBtn');
    const downloadBtn = document.getElementById('downloadBtn');

    if (!restartBtn || !downloadBtn) {
        throw new Error('Tombol hasil tidak ditemukan');
    }

    restartBtn.onclick = () => {
        fetch(`${API_BASE}/restart`, { method: 'POST' })
            .then(() => {
                storage.clear();
                window.location.href = '/';
            });
    };

    downloadBtn.onclick = () => {
        downloadResult(data);
    };
}

function downloadResult(data) {
    const content = `
HASIL KONSULTASI SIPEKAR
Sistem Pakar Perencanaan Karir Mahasiswa
=====================================

Tanggal: ${new Date().toLocaleString('id-ID')}

HASIL DIAGNOSIS
${data.phase || 'N/A'}
${data.diagnosis || 'N/A'}

REKOMENDASI
${data.recommendation || 'N/A'}

JAWABAN ANDA
${JSON.stringify(answers, null, 2)}

=====================================
Sistem ini dibuat berdasarkan Model Expert System Development Life Cycle (Durkin)
dan filosofi Mantiq untuk Clarity Pribadi.
    `;

    const blob = new Blob([content], { type: 'text/plain' });
    const url = window.URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = `SIPEKAR_Hasil_${Date.now()}.txt`;
    document.body.appendChild(a);
    a.click();
    window.URL.revokeObjectURL(url);
    document.body.removeChild(a);
}

function showQuestion() {
    document.getElementById('questionContainer').style.display = 'block';
    document.getElementById('progressContainer').style.display = 'block';
    document.getElementById('nextBtn').disabled = !answers[currentQuestionId];
}

function showLoading(show) {
    document.getElementById('loadingContainer').style.display = show ? 'block' : 'none';
}

function escapeHtml(text) {
    const map = {
        '&': '&amp;',
        '<': '&lt;',
        '>': '&gt;',
        '"': '&quot;',
        "'": '&#039;'
    };
    return text.replace(/[&<>"']/g, m => map[m]);
}

// Setup Next button
document.addEventListener('DOMContentLoaded', function() {
    const nextBtn = document.getElementById('nextBtn');
    if (nextBtn) {
        nextBtn.addEventListener('click', loadNextQuestion);
    }
});
