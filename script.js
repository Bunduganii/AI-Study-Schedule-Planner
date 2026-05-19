let subjects = [];

document.querySelectorAll('.tab').forEach(t => t.addEventListener('click', e => {
    document.querySelectorAll('.tab').forEach(b => b.classList.remove('active'));
    e.target.classList.add('active');
    document.querySelectorAll('main').forEach(m => m.style.display = 'none');
    document.getElementById('view-' + e.target.dataset.target).style.display = 'block';
}));

document.querySelectorAll('.diff-btn').forEach(b => b.addEventListener('click', e => {
    document.querySelectorAll('.diff-btn').forEach(btn => btn.classList.remove('active'));
    e.target.classList.add('active');
}));

document.getElementById('hours').addEventListener('input', e => document.getElementById('hoursVal').textContent = e.target.value + 'h');
document.getElementById('days').addEventListener('input', e => document.getElementById('daysVal').textContent = e.target.value + ' days');

document.getElementById('generateBtn').addEventListener('click', async () => {
    const name = document.getElementById('subjName').value || 'Untitled Topic';
    const diff = document.querySelector('.diff-btn.active').dataset.val;
    const days = parseInt(document.getElementById('days').value) || 1;
    
    subjects.push({ name, diff, days, completed: false });
    document.getElementById('subjName').value = '';
    await fetchAndRender();
});

async function fetchAndRender() {
    const hours = parseFloat(document.getElementById('hours').value) || 1;
    
    // Call Python AI Backend
    const response = await fetch('/api/schedule', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ subjects, hours })
    });
    const data = await response.json();
    
    renderTimeline(data.optimized);
    renderExtras();
    updateProgress(hours);
}

function renderTimeline(optimizedSubjects) {
    const cont = document.getElementById('timelineContainer');
    cont.innerHTML = '';
    
    if (!optimizedSubjects.length) { cont.innerHTML = '<p style="text-align:center;color:#888;padding:20px;">All caught up! 🎉</p>'; return; }

    let curHr = 9, curMin = 0;
    optimizedSubjects.forEach(s => {
        const mins = Math.round(s.allocated_hours * 60);
        const timeStr = `${curHr.toString().padStart(2,'0')}:${curMin.toString().padStart(2,'0')} ${curHr>=12?'PM':'AM'}`;
        curMin += mins; while(curMin >= 60) { curHr++; curMin -= 60; }
        
        cont.innerHTML += `
            <div class="task-item ${s.diff}" onclick="markDone('${s.name}')" title="Click to complete">
                <div class="task-time">${timeStr}<small>${mins} min</small></div>
                <div class="task-content"><h4>${s.name}</h4><p>AI Priority Focus</p></div>
                <div class="badge ${s.diff}">${s.diff}</div>
            </div>`;
    });
}

function renderExtras() {
    const hc = document.getElementById('historyContainer');
    const rc = document.getElementById('resourcesContainer');
    hc.innerHTML = ''; rc.innerHTML = '';
    
    subjects.forEach(s => {
        if(s.completed) hc.innerHTML += `<div class="task-item ${s.diff}"><div class="task-content"><h4>${s.name}</h4><p>Completed.</p></div><div class="badge">DONE</div></div>`;
        rc.innerHTML += `<div class="task-item ${s.diff}"><div class="task-content"><h4>${s.name} Guides</h4><p><a href="https://www.youtube.com/results?search_query=${encodeURIComponent(s.name)}+tutorial" target="_blank">Search YouTube for ${s.name}</a></p></div><div class="badge ${s.diff}">LINK</div></div>`;
    });
    if(!hc.innerHTML) hc.innerHTML = '<p style="text-align:center;color:#888;padding:20px;">No history yet.</p>';
    if(!rc.innerHTML) rc.innerHTML = '<p style="text-align:center;color:#888;padding:20px;">Add subjects.</p>';
}

async function markDone(name) {
    const s = subjects.find(x => x.name === name);
    if(s) { s.completed = true; await fetchAndRender(); }
}

function updateProgress(hrs) {
    const total = subjects.length, done = subjects.filter(s => s.completed).length;
    const pct = total === 0 ? 0 : Math.round((done / total) * 100);
    document.getElementById('progressPct').textContent = pct + '%';
    document.getElementById('progFill').style.width = pct + '%';
    document.getElementById('tasksDone').textContent = done;
    document.getElementById('totalTasks').textContent = total;
    document.getElementById('focusScore').textContent = pct + (done * 15);
}
