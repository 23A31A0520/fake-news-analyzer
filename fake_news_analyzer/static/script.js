document.addEventListener('DOMContentLoaded', () => {
    const newsInput = document.getElementById('news-text');
    const imageInput = document.getElementById('image-input');
    const analyzeBtn = document.getElementById('analyze-btn');
    const resultArea = document.getElementById('result-area');
    const loadingSpinner = document.getElementById('loading');
    const dropArea = document.getElementById('drop-area');
    const fileMsg = document.querySelector('.file-msg');

    // Enable button only if text is present
    newsInput.addEventListener('input', () => {
        analyzeBtn.disabled = newsInput.value.trim().length === 0;
    });

    // File Input Logic
    imageInput.addEventListener('change', handleFileSelect);

    // Drag and Drop Logic
    ['dragenter', 'dragover', 'dragleave', 'drop'].forEach(eventName => {
        dropArea.addEventListener(eventName, preventDefaults, false);
    });

    function preventDefaults(e) {
        e.preventDefault();
        e.stopPropagation();
    }

    dropArea.addEventListener('highlight', () => dropArea.classList.add('highlight'));
    dropArea.addEventListener('unhighlight', () => dropArea.classList.remove('highlight'));

    dropArea.addEventListener('drop', (e) => {
        const dt = e.dataTransfer;
        const files = dt.files;
        if (files.length > 0) {
            imageInput.files = files;
            handleFileSelect();
        }
    });

    function handleFileSelect() {
        if (imageInput.files.length > 0) {
            const fileName = imageInput.files[0].name;
            fileMsg.textContent = fileName;
            fileMsg.style.color = '#38bdf8';
        }
    }

    // Analyze Button Logic
    analyzeBtn.addEventListener('click', async () => {
        const text = newsInput.value.trim();
        if (!text) return;

        // Reset UI
        resultArea.classList.remove('visible');
        analyzeBtn.style.display = 'none';
        loadingSpinner.style.display = 'block';

        const formData = new FormData();
        formData.append('text', text);
        if (imageInput.files.length > 0) {
            formData.append('image', imageInput.files[0]);
        }

        try {
            const response = await fetch('/analyze', {
                method: 'POST',
                body: formData
            });

            if (!response.ok) throw new Error('Analysis failed');

            const data = await response.json();
            displayResults(data);

        } catch (error) {
            console.error('Error:', error);
            alert('An error occurred during analysis. Please try again.');
        } finally {
            loadingSpinner.style.display = 'none';
            analyzeBtn.style.display = 'block';
        }
    });

    function displayResults(data) {
        const realProb = data.real_prob;
        const fakeProb = data.fake_prob;
        const label = data.label;

        // Update Text
        document.getElementById('score-real').textContent = realProb;
        document.getElementById('score-fake').textContent = fakeProb;

        const verdictElement = document.getElementById('final-verdict');
        verdictElement.textContent = label === 'REAL' ? 'LIKELY REAL' : (label === 'FAKE' ? 'LIKELY FAKE' : 'UNCERTAIN');
        verdictElement.style.color = label === 'REAL' ? 'var(--real-color)' : (label === 'FAKE' ? 'var(--fake-color)' : '#fbbf24');

        // Update Bars
        const barReal = document.getElementById('bar-real');
        const barFake = document.getElementById('bar-fake');

        // Reset widths first to trigger animation
        barReal.style.width = '0%';
        barFake.style.width = '0%';

        // Make visible
        resultArea.classList.add('visible');

        // Force reflow
        void barReal.offsetWidth;

        // Set new widths
        // We use flex-grow or percentage widths. 
        // Logic: The bar container is full width. 
        // If Real is 70% and Fake 30%, we want green bar to be 70% and red 30%?
        // Or stacked?
        // Let's do stacked or separate. The design showed a split bar.
        // Let's interpret the CSS: bar-real and bar-fake are siblings in bar-container.
        
        barReal.style.width = `${realProb}%`;
        barFake.style.width = `${fakeProb}%`;
    }
});
