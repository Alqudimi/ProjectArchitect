import React from 'react';
import './HomePage.css';

const HomePage = () => {
  return (
    <div className="home-page">
      <div className="container">
        <div className="hero-section">
          <h1>مرحباً بك في {{ project_name }}</h1>
          <p>تطبيق React احترافي تم إنشاؤه باستخدام أحدث التقنيات</p>
          <button className="btn btn-primary">ابدأ الآن</button>
        </div>
        
        <div className="features-section">
          <h2>الميزات</h2>
          <div className="features-grid">
            <div className="feature-card card">
              <h3>سريع</h3>
              <p>تطبيق محسن للأداء العالي</p>
            </div>
            <div className="feature-card card">
              <h3>مرن</h3>
              <p>قابل للتخصيص حسب احتياجاتك</p>
            </div>
            <div className="feature-card card">
              <h3>حديث</h3>
              <p>يستخدم أحدث تقنيات React</p>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};

export default HomePage;