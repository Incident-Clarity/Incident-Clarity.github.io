const dialog = document.querySelector('dialog')
const input = dialog.querySelector('input')
const results = document.querySelector('#results')
const menu = document.querySelector('.menu')
let pages
const modeButton = document.querySelector('#mode')
const theme = document.documentElement.dataset
const modes = {
  dark: { next: 'light', label: 'Light' },
  light: { next: 'blood', label: 'Cyber Blood' },
  blood: { next: 'dark', label: 'Dark' }
}
function updateModeLabel() {
  const label = 'Switch to ' + modes[theme.mode].label
  modeButton.title = label
  modeButton.setAttribute('aria-label', label)
}
updateModeLabel()
modeButton.onclick = () => {
  theme.mode = modes[theme.mode].next
  updateModeLabel()
  try { localStorage.mode = theme.mode } catch {}
}
document.addEventListener('click', event => {
  if (menu && !menu.contains(event.target)) menu.open = false
})
document.addEventListener('keydown', event => {
  if (event.key === 'Escape' && menu) menu.open = false
})
const retry = dialog.querySelector('#retry-search')
let loading = false
async function loadIndex() {
  if (pages || loading) return
  loading = true
  retry.hidden = true
  results.textContent = 'Loading articles…'
  try {
    const response = await fetch('/index.json')
    if (!response.ok) throw new Error('Index request failed')
    const index = await response.json()
    if (!Array.isArray(index)) throw new Error('Invalid index')
    pages = index
    renderResults()
  } catch {
    pages = undefined
    results.textContent = 'Search unavailable. Try again.'
    retry.hidden = false
  } finally {
    loading = false
  }
}
document.querySelector('#search').onclick = () => {
  dialog.showModal()
  input.select()
  loadIndex()
}
dialog.querySelector('#close-search').onclick = () => dialog.close()
dialog.querySelector('form').onsubmit = event => {
  event.preventDefault()
  results.querySelector('a')?.click()
}
retry.onclick = () => {
  input.focus()
  loadIndex()
}
input.oninput = renderResults
function renderResults() {
  if (!pages) return
  const query = input.value.trim().toLowerCase()
  results.replaceChildren()
  if (!query) return
  for (const item of pages) {
    if (![item.title,item.tags,item.text].join(' ').toLowerCase().includes(query)) continue
    const link = document.createElement('a')
    link.href = item.url
    link.textContent = item.title
    results.append(link)
  }
  if (!results.childElementCount) results.textContent = 'No matches'
}
document.querySelectorAll('article pre').forEach(pre => {
  const block = document.createElement('div')
  block.className = 'snippet'
  const bar = document.createElement('div')
  bar.className = 'toolbar'
  const code = pre.querySelector('code') || pre
  const language = document.createElement('span')
  language.textContent = code.dataset.lang || code.className.match(/language-([\w+-]+)/)?.[1] || 'text'
  const copy = document.createElement('button')
  copy.type = 'button'
  copy.setAttribute('aria-live', 'polite')
  copy.textContent = 'Copy'
  copy.onclick = async () => {
    try {
      await navigator.clipboard.writeText(code.textContent)
      copy.textContent = 'Copied'
    } catch {
      const selection = window.getSelection()
      selection.selectAllChildren(code)
      if (document.execCommand?.('copy')) {
        selection.removeAllRanges()
        copy.textContent = 'Copied'
      } else {
        copy.textContent = 'Selected · copy manually'
      }
    }
    setTimeout(() => { copy.textContent = 'Copy' }, 2200)
  }
  pre.before(block)
  bar.append(language, copy)
  block.append(bar, pre)
})
