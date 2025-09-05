<template>
  <div class="home">
    <div class="container">
      <div class="hero-section">
        <h1>مرحباً بك في {{ $store.state.appName }}</h1>
        <p>تطبيق Vue.js احترافي تم إنشاؤه باستخدام أحدث التقنيات</p>
        <button class="btn btn-primary" @click="handleStart">ابدأ الآن</button>
      </div>
      
      <div class="features-section">
        <h2>الميزات</h2>
        <div class="features-grid">
          <div class="feature-card card" v-for="feature in features" :key="feature.id">
            <h3>{{ feature.title }}</h3>
            <p>{{ feature.description }}</p>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
export default {
  name: 'HomeView',
  data() {
    return {
      features: [
        {
          id: 1,
          title: 'سريع',
          description: 'تطبيق محسن للأداء العالي'
        },
        {
          id: 2,
          title: 'مرن',
          description: 'قابل للتخصيص حسب احتياجاتك'
        },
        {
          id: 3,
          title: 'حديث',
          description: 'يستخدم أحدث تقنيات Vue.js'
        }
      ]
    }
  },
  methods: {
    handleStart() {
      alert('مرحباً! ابدأ في تطوير تطبيقك الآن.')
    }
  }
}
</script>

<style scoped>
.hero-section {
  text-align: center;
  padding: 4rem 2rem;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
  border-radius: 10px;
  margin-bottom: 3rem;
}

.hero-section h1 {
  font-size: 3rem;
  margin-bottom: 1rem;
}

.hero-section p {
  font-size: 1.2rem;
  margin-bottom: 2rem;
  opacity: 0.9;
}

.features-section h2 {
  text-align: center;
  margin-bottom: 2rem;
  color: #343a40;
}

.features-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
  gap: 2rem;
  margin-top: 2rem;
}

.feature-card {
  text-align: center;
  transition: transform 0.3s ease;
}

.feature-card:hover {
  transform: translateY(-5px);
}

.feature-card h3 {
  color: #007bff;
  margin-bottom: 1rem;
}

@media (max-width: 768px) {
  .hero-section h1 {
    font-size: 2rem;
  }
  
  .hero-section {
    padding: 2rem 1rem;
  }
}
</style>