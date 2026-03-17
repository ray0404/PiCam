document.addEventListener('DOMContentLoaded', () => {
    const videoFeed = document.getElementById('video_feed');
    const statusText = document.getElementById('status-text');

    videoFeed.addEventListener('error', () => {
        statusText.textContent = 'Disconnected';
        statusText.style.color = '#ff5252';
    });

    // Check connection periodically (optional)
    setInterval(() => {
        if (videoFeed.complete && videoFeed.naturalHeight !== 0) {
            statusText.textContent = 'Connected';
            statusText.style.color = '#00e676';
        } else {
            statusText.textContent = 'Reconnecting...';
            statusText.style.color = '#ff9100';
        }
    }, 5000);
});
