import React from 'react';
import './{{component_name|title}}Page.css';

const {{component_name|title}}Page = () => {
  return (
    <div className="{{component_name|lower}}-page">
      <div className="container">
        <h1>صفحة {{component_name|title}}</h1>
        <div className="card">
          <p>مرحباً بك في صفحة {{component_name|title}}.</p>
          <p>يمكنك تخصيص هذه الصفحة حسب احتياجاتك.</p>
        </div>
      </div>
    </div>
  );
};

export default {{component_name|title}}Page;