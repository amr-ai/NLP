// ==================== DOM ELEMENTS ==================== 
const form = document.getElementById('preprocessForm');
const textInput = document.getElementById('text');
const languageInput = document.getElementById('language');
const langButtons = document.querySelectorAll('.lang-btn');
const resultsSection = document.getElementById('resultsSection');
const loadingSpinner = document.getElementById('loadingSpinner');
const errorMessage = document.getElementById('errorMessage');
const originalTextDiv = document.getElementById('originalText');
const processedTextDiv = document.getElementById('processedText');
const stepsAppliedDiv = document.getElementById('stepsApplied');

// ==================== EVENT LISTENERS ==================== 
// Language Selection
langButtons.forEach(btn => {
    btn.addEventListener('click', (e) => {
        e.preventDefault();
        langButtons.forEach(b => b.classList.remove('active'));
        btn.classList.add('active');
        languageInput.value = btn.dataset.lang;
    });
});

// Form Submission
form.addEventListener('submit', handleFormSubmit);

// ==================== FORM SUBMISSION HANDLER ==================== 
async function handleFormSubmit(e) {
    e.preventDefault();

    const text = textInput.value.trim();
    if (!text) {
        showError('Please enter some text to process');
        return;
    }

    // Show loading, hide results and errors
    loadingSpinner.classList.remove('hidden');
    resultsSection.classList.add('hidden');
    errorMessage.classList.add('hidden');

    try {
        // Build request payload
        const payload = {
            text: text,
            language: languageInput.value,
            remove_stopwords: document.getElementById('removeStopwords').checked,
            lemmatize: document.getElementById('lemmatize').checked,
            stemming: document.getElementById('stemming').checked,
            remove_punctuation: document.getElementById('removePunctuation').checked,
            remove_numbers: document.getElementById('removeNumbers').checked
        };

        // Send request to API
        const response = await fetch('/api/preprocess', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify(payload)
        });

        if (!response.ok) {
            const error = await response.json();
            throw new Error(error.detail || 'Failed to process text');
        }

        const data = await response.json();

        // Display results
        displayResults(data);

    } catch (error) {
        showError(error.message);
        console.error('Error:', error);
    } finally {
        loadingSpinner.classList.add('hidden');
    }
}

// ==================== DISPLAY RESULTS ==================== 
function displayResults(data) {
    // Display original text
    originalTextDiv.textContent = data.original;

    // Display processed text
    processedTextDiv.innerHTML = formatProcessedText(data.processed);

    // Display steps applied
    stepsAppliedDiv.innerHTML = data.steps_applied
        .map(step => `<span class="step-badge">${formatStepName(step)}</span>`)
        .join('');

    // Show results section
    resultsSection.classList.remove('hidden');
    
    // Scroll to results
    setTimeout(() => {
        resultsSection.scrollIntoView({ behavior: 'smooth', block: 'start' });
    }, 100);
}

// ==================== FORMAT PROCESSED TEXT ==================== 
function formatProcessedText(text) {
    // Check if it's JSON array (tokenized)
    try {
        const parsed = JSON.parse(text);
        if (Array.isArray(parsed)) {
            return parsed.map(token => `<span class="token">${escapeHtml(token)}</span>`).join(' ');
        }
    } catch (e) {
        // Not JSON, treat as plain text
    }
    
    return escapeHtml(text);
}

// ==================== FORMAT STEP NAMES ==================== 
function formatStepName(step) {
    const stepMap = {
        'clean': '🧹 Clean',
        'lowercase': '🔤 Lowercase',
        'remove_punctuation': '❌ No Punctuation',
        'tokenize': '🔀 Tokenize',
        'remove_stopwords': '🚫 Remove Stopwords',
        'lemmatize': '📖 Lemmatize',
        'stemming': '✂️ Stemming',
        'tashkeel': '🔤 Tashkeel',
        'tatweel': '🔤 Tatweel',
        'normalize_alef': '🔤 Normalize Alef'
    };

    return stepMap[step] || step.replace(/_/g, ' ').replace(/\b\w/g, l => l.toUpperCase());
}

// ==================== SHOW ERROR ==================== 
function showError(message) {
    errorMessage.textContent = '❌ ' + message;
    errorMessage.classList.remove('hidden');
    setTimeout(() => {
        errorMessage.scrollIntoView({ behavior: 'smooth', block: 'start' });
    }, 100);
}

// ==================== COPY RESULTS ==================== 
function copyResults() {
    const text = processedTextDiv.textContent;
    navigator.clipboard.writeText(text).then(() => {
        // Change button text temporarily
        const btn = event.target;
        const originalText = btn.textContent;
        btn.textContent = '✅ Copied!';
        setTimeout(() => {
            btn.textContent = originalText;
        }, 2000);
    }).catch(err => {
        showError('Failed to copy text');
        console.error(err);
    });
}

// ==================== RESET FORM ==================== 
function resetForm() {
    form.reset();
    textInput.focus();
    resultsSection.classList.add('hidden');
    errorMessage.classList.add('hidden');
    loadingSpinner.classList.add('hidden');
}

// ==================== ESCAPE HTML ==================== 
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

// ==================== INITIALIZATION ==================== 
document.addEventListener('DOMContentLoaded', () => {
    textInput.focus();
    console.log('Multilingual Text Preprocessor loaded successfully');
});
