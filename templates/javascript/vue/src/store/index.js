import { createStore } from 'vuex'

export default createStore({
  state: {
    // Global state
    appName: '{{ project_name }}',
    user: null,
    loading: false
  },
  getters: {
    isLoggedIn: state => !!state.user,
    appName: state => state.appName
  },
  mutations: {
    SET_USER(state, user) {
      state.user = user
    },
    SET_LOADING(state, loading) {
      state.loading = loading
    }
  },
  actions: {
    login({ commit }, user) {
      commit('SET_LOADING', true)
      // Simulate API call
      setTimeout(() => {
        commit('SET_USER', user)
        commit('SET_LOADING', false)
      }, 1000)
    },
    logout({ commit }) {
      commit('SET_USER', null)
    }
  },
  modules: {
    // Add modules here
  }
})