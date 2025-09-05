import { shallowMount } from '@vue/test-utils'
import HomeView from '@/views/HomeView.vue'

describe('HomeView.vue', () => {
  it('renders home page', () => {
    const wrapper = shallowMount(HomeView)
    expect(wrapper.exists()).toBe(true)
  })
  
  it('displays welcome message', () => {
    const wrapper = shallowMount(HomeView)
    expect(wrapper.text()).toMatch('مرحباً بك')
  })
})