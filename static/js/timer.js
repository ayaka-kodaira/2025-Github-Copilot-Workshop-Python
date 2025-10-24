document.addEventListener('DOMContentLoaded', function() {
    const timerDisplay = document.getElementById('timer-display');
    const startBtn = document.getElementById('start-btn');
    const resetBtn = document.getElementById('reset-btn');

    function formatTime(sec) {
        const m = String(Math.floor(sec / 60)).padStart(2, '0');
        const s = String(sec % 60).padStart(2, '0');
        return `${m}:${s}`;
    }

    function updateStatus() {
        fetch('/api/timer/status')
            .then(res => res.json())
            .then(data => {
                timerDisplay.textContent = formatTime(data.remaining);
                if (!data.running) {
                    startBtn.disabled = false;
                } else {
                    startBtn.disabled = true;
                }
            });
    }

    startBtn.addEventListener('click', function() {
        fetch('/api/timer/start', {method: 'POST'})
            .then(() => updateStatus());
    });

    resetBtn.addEventListener('click', function() {
        fetch('/api/timer/reset', {method: 'POST'})
            .then(() => updateStatus());
    });

    // 1秒ごとに状態を取得して表示を更新
    setInterval(updateStatus, 1000);
    updateStatus();
});
