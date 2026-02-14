const u = '/api/v';
async function f1() {
    const r = await fetch(u);
    const d = await r.json();
    const c = document.getElementById('c3');
    c.innerHTML = d.items.map(i => `<div>${i.name} <button onclick="f3(${i.id})">X</button></div>`).join('');
}
async function f2(n) {
    await fetch(u, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(n) });
    f1();
}
async function f3(id) {
    await fetch(`${u}/${id}`, { method: 'DELETE' });
    f1();
}
f1();
