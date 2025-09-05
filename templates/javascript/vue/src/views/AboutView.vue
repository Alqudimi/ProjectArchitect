<template>
  <div class="about">
    <div class="container">
      <h1>حول {{ $store.state.appName }}</h1>
      <div class="about-content card">
        <p>
          هذا التطبيق تم إنشاؤه باستخدام Project Template Generator،
          أداة شاملة لإنشاء قوالب مشاريع احترافية.
        </p>
        <p>
          يستخدم التطبيق أحدث تقنيات Vue.js لتوفير تجربة مستخدم ممتازة
          وأداء عالي.
        </p>
      </div>
      
      <div class="tech-stack">
        <h2>التقنيات المستخدمة</h2>
        <div class="tech-list">
          <div class="tech-item" v-for="tech in technologies" :key="tech">
            {{ tech }}
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
export default {
  name: 'AboutView',
  data() {
    return {
      technologies: [
        'Vue.js 3',
        'Vue Router',
        'Vuex',
        'CSS3',
        'Modern JavaScript'
      ]
    }
  }
}
</script>

<style scoped>
.about h1 {
  text-align: center;
  color: #343a40;
  margin-bottom: 2rem;
}

.about-content {
  margin-bottom: 2rem;
}

.about-content p {
  line-height: 1.6;
  margin-bottom: 1rem;
}

.tech-stack h2 {
  color: #007bff;
  margin-bottom: 1rem;
}

.tech-list {
  display: flex;
  flex-wrap: wrap;
  gap: 1rem;
}

.tech-item {
  background: #f8f9fa;
  padding: 0.5rem 1rem;
  border-radius: 5px;
  border-left: 4px solid #007bff;
}
</style>