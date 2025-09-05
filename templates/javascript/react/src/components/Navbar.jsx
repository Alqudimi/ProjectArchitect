import React from 'react';
import { Link } from 'react-router-dom';
import './Navbar.css';

const Navbar = () => {
  return (
    <nav className="navbar">
      <div className="container">
        <div className="navbar-brand">
          <Link to="/">{{ project_name }}</Link>
        </div>
        <ul className="navbar-nav">
          <li>
            <Link to="/" className="nav-link">الرئيسية</Link>
          </li>
          <li>
            <Link to="/about" className="nav-link">حول</Link>
          </li>
        </ul>
      </div>
    </nav>
  );
};

export default Navbar;