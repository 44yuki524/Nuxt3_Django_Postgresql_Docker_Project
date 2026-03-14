export default defineNuxtConfig({
  modules: ['@nuxtjs/tailwindcss'],
  compatibilityData: '2026-03-07',
  devtools: { enabled: true },
  runtimeConfig: {
  public: {
    apiUrl: process.env.API_BASE_URL ? `${process.env.API_BASE_URL}/api/` : 'http://192.168.2.154:8000/api/'
  }
}
  
})
