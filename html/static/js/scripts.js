// Add a button to check if JS is loaded
document.addEventListener('DOMContentLoaded', function() {
    // Create the button
    var btn = document.createElement('button');
    btn.textContent = 'Check JS Loaded';
    btn.id = 'check-js-loaded-btn';
    btn.style.marginBottom = '16px';
    btn.style.padding = '10px 16px';
    btn.style.background = 'var(--color-blue-700)';
    btn.style.color = 'white';
    btn.style.border = 'none';
    btn.style.borderRadius = 'var(--radius-lg)';
    btn.style.cursor = 'pointer';
    // Add click event
    btn.onclick = function() {
        alert('JS successfully loaded!');
    };
    // Insert button at the top of the main content (inside the container if present)
    var container = document.querySelector('main > div');
    if (container) {
        container.insertBefore(btn, container.firstChild);
        return;
    }

    var main = document.querySelector('main');
    if (main) {
        main.insertBefore(btn, main.firstChild);
        return;
    }

    document.body.insertBefore(btn, document.body.firstChild);
});
