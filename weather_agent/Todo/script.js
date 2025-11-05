(function() {
  const STORAGE_KEY = 'todos.pinkgreen.v1';
  const listEl = document.getElementById('todo-list');
  const formEl = document.getElementById('todo-form');
  const titleEl = document.getElementById('todo-title');
  const notesEl = document.getElementById('todo-notes');
  const clearCompletedBtn = document.getElementById('clear-completed');
  const filtersEl = document.getElementById('filters');

  let todos = load();
  let filter = 'all'; // all | active | completed

  function uid() { return Date.now() + Math.random().toString(16).slice(2); }

  function load() {
    try { return JSON.parse(localStorage.getItem(STORAGE_KEY)) || []; }
    catch { return []; }
  }
  function save() { localStorage.setItem(STORAGE_KEY, JSON.stringify(todos)); }

  function addTodo(title, notes) {
    const todo = { id: uid(), title: title.trim(), notes: (notes||'').trim(), completed: false, createdAt: Date.now(), updatedAt: Date.now() };
    todos.unshift(todo);
    save();
    render();
  }

  function updateTodo(id, updates) {
    const idx = todos.findIndex(t => t.id === id);
    if (idx !== -1) {
      todos[idx] = { ...todos[idx], ...updates, updatedAt: Date.now() };
      save();
      render();
    }
  }

  function deleteTodo(id) {
    todos = todos.filter(t => t.id !== id);
    save();
    render();
  }

  function clearCompleted() {
    todos = todos.filter(t => !t.completed);
    save();
    render();
  }

  function filteredTodos() {
    if (filter === 'active') return todos.filter(t => !t.completed);
    if (filter === 'completed') return todos.filter(t => t.completed);
    return todos;
  }

  function render() {
    const items = filteredTodos().map(todo => {
      const completedClass = todo.completed ? 'completed' : '';
      const borderClass = todo.completed ? 'border-green' : 'border-pink';
      return `
<li class="todo-item ${completedClass} ${borderClass}" data-id="${todo.id}">
  <input type="checkbox" class="toggle" ${todo.completed ? 'checked' : ''} aria-label="Toggle completed">
  <div class="content">
    <div class="title">${escapeHtml(todo.title)}</div>
    ${todo.notes ? `<div class="notes">${escapeHtml(todo.notes)}</div>` : ''}
  </div>
  <div class="item-actions">
    <button class="btn small ghost btn-edit" aria-label="Edit">Edit</button>
    <button class="btn small danger btn-delete" aria-label="Delete">Delete</button>
  </div>
</li>`;
    }).join('');
    listEl.innerHTML = items || '<li class="todo-item border-pink"><div class="content"><div class="title">No tasks yet</div><div class="notes">Add something to get started ✨</div></div></li>';
  }

  function escapeHtml(str) {
    return String(str)
      .replace(/&/g, '&amp;')
      .replace(/</g, '&lt;')
      .replace(/>/g, '&gt;')
      .replace(/\"/g, '&quot;')
      .replace(/'/g, '&#039;');
  }

  // Editing helpers
  function enterEditMode(li, todo) {
    li.classList.add('editing');
    const content = li.querySelector('.content');
    const actions = li.querySelector('.item-actions');
    content.innerHTML = `
      <input class="edit-input edit-title" type="text" value="${escapeAttribute(todo.title)}" maxlength="120" />
      <input class="edit-input edit-notes" type="text" value="${escapeAttribute(todo.notes || '')}" maxlength="240" placeholder="Notes (optional)" />
    `;
    actions.innerHTML = `
      <button class="btn small success btn-save">Save</button>
      <button class="btn small ghost btn-cancel">Cancel</button>
      <button class="btn small danger btn-delete">Delete</button>
    `;
    content.querySelector('.edit-title').focus();
  }

  function escapeAttribute(str) {
    return String(str).replace(/\"/g, '&quot;');
  }

  // Event: add
  formEl.addEventListener('submit', (e) => {
    e.preventDefault();
    const title = titleEl.value.trim();
    const notes = notesEl.value.trim();
    if (!title) { titleEl.focus(); return; }
    addTodo(title, notes);
    formEl.reset();
    titleEl.focus();
  });

  // Event: list interactions (event delegation)
  listEl.addEventListener('click', (e) => {
    const li = e.target.closest('.todo-item');
    if (!li) return;
    const id = li.getAttribute('data-id');

    if (e.target.classList.contains('btn-delete')) {
      deleteTodo(id);
      return;
    }
    if (e.target.classList.contains('btn-edit')) {
      const todo = todos.find(t => t.id === id);
      enterEditMode(li, todo);
      return;
    }
    if (e.target.classList.contains('btn-save')) {
      const titleInput = li.querySelector('.edit-title');
      const notesInput = li.querySelector('.edit-notes');
      const newTitle = titleInput.value.trim();
      const newNotes = notesInput.value.trim();
      if (!newTitle) { titleInput.focus(); return; }
      updateTodo(id, { title: newTitle, notes: newNotes });
      return;
    }
    if (e.target.classList.contains('btn-cancel')) {
      render();
      return;
    }
  });

  // Toggle completed
  listEl.addEventListener('change', (e) => {
    if (e.target.classList.contains('toggle')) {
      const li = e.target.closest('.todo-item');
      const id = li.getAttribute('data-id');
      updateTodo(id, { completed: e.target.checked });
    }
  });

  // Quick edit on double-click title
  listEl.addEventListener('dblclick', (e) => {
    const titleDiv = e.target.closest('.title');
    if (!titleDiv) return;
    const li = e.target.closest('.todo-item');
    const id = li.getAttribute('data-id');
    const todo = todos.find(t => t.id === id);
    enterEditMode(li, todo);
  });

  // Filters
  filtersEl.addEventListener('click', (e) => {
    const btn = e.target.closest('[data-filter]');
    if (!btn) return;
    filter = btn.getAttribute('data-filter');
    [...filtersEl.querySelectorAll('.chip')].forEach(c => c.classList.toggle('active', c === btn));
    render();
  });

  // Clear completed
  clearCompletedBtn.addEventListener('click', () => {
    clearCompleted();
  });

  // Initial render
  render();
})();
