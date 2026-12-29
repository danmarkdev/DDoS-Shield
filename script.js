const $ = id => document.getElementById(id)
const LIVE_URL = 'https://drosalejos.vercel.app/api/shield'
const history = Array.from({ length: 30 }, () => [0, 0])
let data = { inspected: 0, blocked: 0, attacks: [] }
let previous = null
let connected = false

function render() {
  const now = Date.now()
  const active = data.attacks.filter(attack => attack.until > now).length
  $('verdict').textContent = !connected ? 'NOT CONNECTED' : active ? 'UNDER ATTACK' : 'SECURE'
  $('source').textContent = connected ? 'Live data from your portfolio' : 'Cannot read data from your portfolio'
  $('detail').textContent = !connected
    ? 'Deploy middleware.js in your portfolio repo.'
    : active ? `Blocking ${active} attacker IP${active > 1 ? 's' : ''}.` : 'No attackers blocked right now.'
  $('status').classList.toggle('alert', !connected || active > 0)
  $('total').textContent = data.inspected
  $('allowed').textContent = Math.max(0, data.inspected - data.blocked)
  $('blocked').textContent = data.blocked
  $('active').textContent = active

  const peak = Math.max(10, ...history.map(([blocked, allowed]) => blocked + allowed))
  $('chart').replaceChildren(...history.map(values => {
    const column = document.createElement('div')
    column.className = 'column'
    column.title = `${values[1]} allowed, ${values[0]} blocked`
    values.forEach(value => {
      const part = document.createElement('i')
      part.style.height = `${value / peak * 100}%`
      column.appendChild(part)
    })
    return column
  }))

  const query = $('filter').value.trim().toLowerCase()
  const list = data.attacks.map(attack => [
    new Date(attack.time).toLocaleTimeString('en-US', { timeZone: 'Asia/Manila' }),
    attack.ip,
    attack.path,
    attack.dropped,
    attack.until > now ? 'BLOCKED' : 'EXPIRED'
  ]).filter(values => values.join(' ').toLowerCase().includes(query))

  $('rows').replaceChildren()
  for (const values of list.length ? list : [['No attackers to show.']]) {
    const row = $('rows').insertRow()
    values.forEach(value => {
      const cell = row.insertCell()
      cell.textContent = value
      if (values.length === 1) cell.colSpan = 5
      if (value === 'BLOCKED') cell.className = 'bad'
    })
  }
}

async function refresh() {
  try {
    const response = await fetch(LIVE_URL, { cache: 'no-store' })
    if (!response.ok) throw new Error()
    const next = await response.json()
    const blocked = previous ? Math.max(0, next.blocked - previous.blocked) : 0
    const total = previous ? Math.max(0, next.inspected - previous.inspected) : 0
    history.push([blocked, Math.max(0, total - blocked)])
    history.shift()
    previous = next
    data = next
    connected = true
  } catch {
    connected = false
  }
  render()
  setTimeout(refresh, 4000)
}

$('filter').addEventListener('input', render)
refresh()
