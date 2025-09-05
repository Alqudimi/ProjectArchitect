import React from 'react';
import './About.css';

const About = () => {
  return (
    <div className="about-page">
      <div className="container">
        <div className="about-content">
          <h1>حول {{ project_name }}</h1>
          <div className="card">
            <p>
              هذا التطبيق تم إنشاؤه باستخدام Project Template Generator،
              أداة شاملة لإنشاء قوالب مشاريع احترافية.
            </p>
            <p>
              يستخدم التطبيق أحدث تقنيات React لتوفير تجربة مستخدم ممتازة
              وأداء عالي.
            </p>
          </div>
          
          <div className="tech-stack">
            <h2>التقنيات المستخدمة</h2>
            <ul>
              <li>React 18</li>
              <li>React Router</li>
              <li>CSS3</li>
              <li>Modern JavaScript</li>
            </ul>
          </div>
        </div>
      </div>
    </div>
  );
};

export default About;