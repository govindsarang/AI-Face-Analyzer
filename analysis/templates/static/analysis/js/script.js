/**
 * AI Face Analyzer — Main JavaScript
 * Handles: Camera, Capture, Loading, Results routing
 */

'use strict';

// ============================================================
// DOM References
// ============================================================
const video         = document.getElementById('video-feed');
const canvas        = document.getElementById('capture-canvas');
const placeholder   = document.getElementById('camera-placeholder');
const startBtn      = document.getElementById('btn-start-camera');
const stopBtn       = document.getElementById('btn-stop-camera');
const analyzeBtn    = document.getElementById('btn-analyze');
const cameraFrame   = document.getElementById('camera-frame');
const statusMsg     = document.getElementById('camera-status-msg');
const loadingOverlay= document.getElementById('loading-overlay');
const scrollProgress= document.getElementById('scroll-progress');
const navbar        = document.getElementById('navbar');

let currentStream   = null;
let stepTimer       = null;

// ============================================================
// Scroll Progress & Navbar
// ============================================================
window.addEventListener('scroll', () => {
  const scrolled = window.scrollY;
  const total    = document.documentElement.scrollHeight - window.innerHeight;
  const pct      = total > 0 ? (scrolled / total) * 100 : 0;

  if (scrollProgress) {
    scrollProgress.style.width = pct + '%';
  }

  if (navbar) {
    navbar.classList.toggle('scrolled', scrolled > 16);
  }
});

// ============================================================
// Smooth scroll for nav / CTA anchors
// ============================================================
document.querySelectorAll('a[href^="#"]').forEach(link => {
  link.addEventListener('click', e => {
    const target = document.querySelector(link.getAttribute('href'));
    if (target) {
      e.preventDefault();
      target.scrollIntoView({ behavior: 'smooth', block: 'start' });
    }
  });
});

// ============================================================
// Intersection Observer — fade-up on scroll
// ============================================================
const fadeObserver = new IntersectionObserver(entries => {
  entries.forEach(entry => {
    if (entry.isIntersecting) {
      entry.target.style.animationPlayState = 'running';
      fadeObserver.unobserve(entry.target);
    }
  });
}, { threshold: 0.1 });

document.querySelectorAll('.animate-fade-up').forEach(el => {
  el.style.animationPlayState = 'paused';
  fadeObserver.observe(el);
});

// ============================================================
// Camera Controls
// ============================================================

/**
 * Start the webcam stream
 */
async function startCamera() {
  try {
    setStatus('Requesting camera access…', '');
    startBtn.disabled = true;

    const stream = await navigator.mediaDevices.getUserMedia({
      video: { width: { ideal: 1280 }, height: { ideal: 720 }, facingMode: 'user' },
      audio: false
    });

    currentStream = stream;
    video.srcObject = stream;
    video.style.display = 'block';

    video.onloadedmetadata = () => {
      video.play();

      // Update UI to active state
      if (placeholder) placeholder.style.display = 'none';
      if (cameraFrame) cameraFrame.classList.add('camera-active');

      startBtn.style.display = 'none';
      stopBtn.style.display  = 'flex';
      analyzeBtn.disabled    = false;

      setStatus('Camera is live. Position your face in the frame.', 'ready');
      showToast('Camera started successfully', 'success');
    };

  } catch (err) {
    startBtn.disabled = false;
    console.error('Camera error:', err);

    let msg = 'Could not access camera.';
    if (err.name === 'NotAllowedError')   msg = 'Camera permission denied. Please allow camera access.';
    if (err.name === 'NotFoundError')     msg = 'No camera found. Please connect a webcam.';
    if (err.name === 'NotReadableError')  msg = 'Camera is already in use by another application.';

    setStatus(msg, 'error');
    showToast(msg, 'error');
  }
}

/**
 * Stop the webcam stream
 */
function stopCamera() {
  if (currentStream) {
    currentStream.getTracks().forEach(t => t.stop());
    currentStream = null;
  }

  video.srcObject  = null;
  video.style.display = 'none';

  if (placeholder) placeholder.style.display = 'flex';
  if (cameraFrame) cameraFrame.classList.remove('camera-active');

  startBtn.disabled  = false;
  startBtn.style.display = 'flex';
  stopBtn.style.display  = 'none';
  analyzeBtn.disabled    = true;

  setStatus('Camera stopped. Click "Start Camera" to try again.', '');
  showToast('Camera stopped', 'info');
}

/**
 * Capture a frame and trigger analysis
 */
async function analyzeFrame() {
  if (!currentStream || !video.srcObject) {
    showToast('Please start the camera first.', 'error');
    return;
  }

  // Draw frame to hidden canvas
  const ctx = canvas.getContext('2d');
  canvas.width  = video.videoWidth  || 640;
  canvas.height = video.videoHeight || 480;
  ctx.drawImage(video, 0, 0, canvas.width, canvas.height);

  const imageData = canvas.toDataURL('image/jpeg', 0.92);

  showLoading();
  animateLoadingSteps();

  // POST captured frame to Django backend
  const csrfToken = getCsrfToken();

  try {
    const response = await fetch('/analyze/', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'X-CSRFToken': csrfToken,
      },
      body: JSON.stringify({ image: imageData })
    });

    if (!response.ok) {
      throw new Error(`Server responded with ${response.status}`);
    }

    const result = await response.json();

    hideLoading();

    if (result.success) {
      // Store results in sessionStorage and redirect
      sessionStorage.setItem('faceAnalysisResults', JSON.stringify(result));
      window.location.href = '/results/';
    } else {
      showToast(result.error || 'Analysis failed. Please try again.', 'error');
    }

  } catch (err) {
    hideLoading();
    console.error('Analysis error:', err);

    showToast(
        'Backend analysis pipeline not connected yet.',
        'error'
    );
  }
}

// ============================================================
// Loading Overlay
// ============================================================
const loadingStepsData = [
  { icon: '📸', text: 'Processing image…' },
  { icon: '🔍', text: 'Detecting face landmarks…' },
  { icon: '📐', text: 'Calculating measurements…' },
  { icon: '⚖️', text: 'Analyzing symmetry…' },
  { icon: '📊', text: 'Generating report…' },
];

function showLoading() {
  if (loadingOverlay) {
    loadingOverlay.classList.add('active');
    // Rebuild steps
    const stepsEl = loadingOverlay.querySelector('.loading-steps');
    if (stepsEl) {
      stepsEl.innerHTML = loadingStepsData.map((s, i) =>
        `<div class="loading-step" id="lstep-${i}">
           <div class="loading-step-icon" aria-hidden="true">·</div>
           <span>${s.icon} ${s.text}</span>
         </div>`
      ).join('');
    }
  }
}

function hideLoading() {
  if (loadingOverlay) loadingOverlay.classList.remove('active');
  if (stepTimer) clearTimeout(stepTimer);
}

function animateLoadingSteps() {
  let idx = 0;
  function nextStep() {
    // Mark previous done
    if (idx > 0) {
      const prev = document.getElementById(`lstep-${idx - 1}`);
      if (prev) {
        prev.classList.remove('active');
        prev.classList.add('done');
        const icon = prev.querySelector('.loading-step-icon');
        if (icon) icon.textContent = '✓';
      }
    }
    if (idx < loadingStepsData.length) {
      const curr = document.getElementById(`lstep-${idx}`);
      if (curr) curr.classList.add('active');
      idx++;
      stepTimer = setTimeout(nextStep, 600);
    }
  }
  nextStep();
}

// ============================================================
// Status Message
// ============================================================
function setStatus(msg, type) {
  if (!statusMsg) return;
  statusMsg.textContent = msg;
  statusMsg.className   = 'camera-status-msg';
  if (type) statusMsg.classList.add(type);
}

// ============================================================
// Toast Notifications
// ============================================================
function showToast(message, type = 'info') {
  const container = document.getElementById('toast-container');
  if (!container) return;

  const icons = { success: '✅', error: '❌', info: 'ℹ️' };
  const toast = document.createElement('div');
  toast.className = `toast ${type}`;
  toast.innerHTML = `
    <span class="toast-icon">${icons[type] || 'ℹ️'}</span>
    <span class="toast-text">${message}</span>
  `;

  container.appendChild(toast);

  setTimeout(() => {
    toast.style.transition = 'opacity 0.3s, transform 0.3s';
    toast.style.opacity    = '0';
    toast.style.transform  = 'translateY(8px)';
    setTimeout(() => toast.remove(), 300);
  }, 3500);
}

// ============================================================
// CSRF Token Helper
// ============================================================
function getCsrfToken() {
  const cookie = document.cookie.split(';').find(c => c.trim().startsWith('csrftoken='));
  if (cookie) return cookie.trim().split('=')[1];
  const meta = document.querySelector('meta[name="csrf-token"]');
  return meta ? meta.content : '';
}


// ============================================================
// Results Page Rendering
// ============================================================
function initResultsPage() {
  const data = JSON.parse(sessionStorage.getItem('faceAnalysisResults') || 'null');

  if (!data || !data.success) {
    // No results available — redirect home
    window.location.href = '/';
    return;
  }

  console.log("Results Loaded:", data);
  console.log("Pipeline Data:", data.data);

  const results = data.data;

  renderMeasurements(results.measurements);
  renderRatios(results.ratios);
  renderAnalysis(results.analysis);
  renderSymmetry(results.symmetry_analysis);
  renderValidation(results.validation);
  renderReport(results.report);
 }

function renderReport(report) {
  const el = document.getElementById('results-summary');
  if (!el || !report) return;
  el.textContent = report;
}

// Ensure the summary is set even if the inline template script overwrites it later
window.addEventListener('load', () => {
  const data = JSON.parse(sessionStorage.getItem('faceAnalysisResults') || 'null');
  if (data && data.data && data.data.report) {
    renderReport(data.data.report);
  }
});
function renderMeasurements(m) {
  const el = document.getElementById('results-measurements');
  if (!el || !m) return;
  const fields = [
    ['Face Width',    m.face_width],
    ['Face Height',   m.face_height],
    ['Eye Distance',  m.eye_distance],
    ['Mouth Width',   m.mouth_width],
    ['Nose Width',    m.nose_width],
    ['Jaw Width',     m.jaw_width],
  ];
  el.innerHTML = fields.map(([label, val]) =>
    `<div class="metric-row">
       <span class="metric-label">${label}</span>
       <span class="metric-value value-blue">${val || '—'}</span>
     </div>`
  ).join('');
}

function renderRatios(r) {
  const el = document.getElementById('results-ratios');
  if (!el || !r) return;
  const fields = [
    ['Face Ratio',   r.face_ratio],
    ['Eye Ratio',    r.eye_to_face_ratio],
    ['Mouth Ratio',  r.mouth_to_face_ratio],
    ['Nose Ratio',   r.nose_to_face_ratio],
    ['Jaw Ratio',    r.jaw_to_face_ratio],
  ];
  el.innerHTML = fields.map(([label, val]) => {
    const pct = val !== undefined ? Math.round(val * 100) : 0;
    return `<div class="ratio-item">
      <div class="ratio-header">
        <span class="ratio-label">${label}</span>
        <span class="ratio-value">${val !== undefined ? val.toFixed(2) : '—'}</span>
      </div>
      <div class="ratio-bar-track">
        <div class="ratio-bar-fill" style="width: 0%" data-target="${pct}%"></div>
      </div>
    </div>`;
  }).join('');

  // Animate bars
  requestAnimationFrame(() => {
    document.querySelectorAll('.ratio-bar-fill[data-target]').forEach(bar => {
      setTimeout(() => bar.style.width = bar.dataset.target, 80);
    });
  });
}

function renderAnalysis(a) {
  const el = document.getElementById('results-analysis');
  if (!el || !a) return;
  const fields = [
    ['Face Shape',     a.face_shape, 'badge-purple'],
    ['Jaw Analysis',   a.jaw,        'badge-blue'],
    ['Nose Analysis',  a.nose,       'badge-blue'],
    ['Eye Spacing',    a.eye_spacing,'badge-green'],
    ['Mouth Analysis', a.mouth,      'badge-green'],
  ];
  el.innerHTML = fields.map(([label, val, cls]) =>
    `<div class="analysis-item">
       <span class="analysis-label">${label}</span>
       <span class="badge ${cls}">${val || '—'}</span>
     </div>`
  ).join('');
}

function renderSymmetry(s) {
  const el  = document.getElementById('results-symmetry');
  if (!el || !s) return;

  const fields = [
    ['Symmetry Level',   s.symmetry_level],
    ['Average Difference', s.average_difference],
  ];

  el.innerHTML = fields.map(([label, val]) =>
    `<div class="metric-row">
       <span class="metric-label">${label}</span>
       <span class="metric-value value-green">${val || '—'}</span>
     </div>`
  ).join('');
}

function renderValidation(v) {
  const el = document.getElementById('results-validation');
  if (!el || !v) return;
  const items = [
    {
      label:  'Face Detected',
      detail: v.face_detected ? 'A face was successfully detected in the image.' : 'No face was detected.',
      pass:   v.face_detected,
    },
    {
      label:  'Distance Validation',
      detail: v.distance_valid ? 'Face is at optimal distance from camera.' : 'Please move closer or further from the camera.',
      pass:   v.distance_valid,
    },
    {
      label:  'Head Position',
      detail: v.head_position_valid ? 'Head is correctly positioned (straight facing).' : 'Please look straight at the camera.',
      pass:   v.head_position_valid,
    },
  ];

  el.innerHTML = items.map(item => `
    <div class="validation-item">
      <div class="validation-icon ${item.pass ? 'pass' : 'fail'}">
        ${item.pass ? '✓' : '✗'}
      </div>
      <div class="validation-text">
        <div class="validation-text-label">${item.label}</div>
        <div class="validation-text-detail">${item.detail}</div>
      </div>
      <span class="badge ${item.pass ? 'badge-green' : 'badge-red'}">
        ${item.pass ? 'Pass' : 'Fail'}
      </span>
    </div>
  `).join('');
}

function renderTimestamp(ts) {
  const el = document.getElementById('results-timestamp');
  if (!el || !ts) return;
  const d = new Date(ts);
  el.textContent = `Analyzed on ${d.toLocaleDateString('en-US', {
    weekday: 'long', year: 'numeric', month: 'long', day: 'numeric',
    hour: '2-digit', minute: '2-digit'
  })}`;
}

// ============================================================
// Event Listeners
// ============================================================
document.addEventListener('DOMContentLoaded', () => {

  // Camera buttons
  if (startBtn)   startBtn.addEventListener('click', startCamera);
  if (stopBtn)    stopBtn.addEventListener('click', stopCamera);
  if (analyzeBtn) analyzeBtn.addEventListener('click', analyzeFrame);

  // Results page
  if (document.getElementById('results-measurements')) {
    initResultsPage();
  }

  // "Analyze Now" CTA on hero scrolls to camera
  const heroAnalyzeBtn = document.getElementById('hero-analyze-btn');
  if (heroAnalyzeBtn) {
    heroAnalyzeBtn.addEventListener('click', () => {
      const cam = document.getElementById('camera');
      if (cam) cam.scrollIntoView({ behavior: 'smooth' });
    });
  }
});