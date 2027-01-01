import { createApp } from 'vue'
import './style.css'
import App from './App.vue'
import { homePractice } from './lib/homePractice.js'
import { api, startSendingOutbox } from './lib/api.js'

createApp(App).mount('#app')
startSendingOutbox()

async function checkSavedPractice() {
  if (await homePractice.reconcile(api.checkSavedLearner)) window.location.reload()
}
checkSavedPractice()
window.addEventListener('online', checkSavedPractice)
window.addEventListener('focus', checkSavedPractice)

// Cache the app so it opens without the hub (public/sw.js). Browsers only allow
// this over https or on localhost; elsewhere answers still wait in the outbox.
if (import.meta.env.PROD && 'serviceWorker' in navigator) {
  navigator.serviceWorker.register('/sw.js').catch(() => {})
}
