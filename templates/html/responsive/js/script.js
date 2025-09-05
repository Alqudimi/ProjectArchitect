// DOM Content Loaded
document.addEventListener('DOMContentLoaded', function() {
    // Initialize AOS (Animate On Scroll)
    if (typeof AOS !== 'undefined') {
        AOS.init({
            duration: 800,
            easing: 'ease-in-out',
            once: true,
            offset: 100
        });
    }

    // Initialize all components
    initNavbar();
    initSmoothScrolling();
    initBackToTop();
    initContactForm();
    initAnimations();
    initPerformanceMonitoring();

    console.log('🚀 {{ project_name }} - موقع متجاوب تم تحميله بنجاح!');
});

// Navbar Functions
function initNavbar() {
    const navbar = document.querySelector('.navbar');
    const navLinks = document.querySelectorAll('.nav-link');

    // Navbar scroll effect
    window.addEventListener('scroll', function() {
        if (window.scrollY > 50) {
            navbar.classList.add('scrolled');
        } else {
            navbar.classList.remove('scrolled');
        }
    });

    // Update active nav link on scroll
    window.addEventListener('scroll', function() {
        updateActiveNavLink();
    });

    // Close mobile menu when clicking on a link
    navLinks.forEach(link => {
        link.addEventListener('click', function() {
            const navbarCollapse = document.querySelector('.navbar-collapse');
            if (navbarCollapse.classList.contains('show')) {
                const bsCollapse = new bootstrap.Collapse(navbarCollapse);
                bsCollapse.hide();
            }
        });
    });
}

function updateActiveNavLink() {
    const sections = document.querySelectorAll('section[id]');
    const navLinks = document.querySelectorAll('.nav-link');
    
    let current = '';
    
    sections.forEach(section => {
        const sectionTop = section.offsetTop - 100;
        const sectionHeight = section.clientHeight;
        
        if (window.pageYOffset >= sectionTop && 
            window.pageYOffset < sectionTop + sectionHeight) {
            current = section.getAttribute('id');
        }
    });

    navLinks.forEach(link => {
        link.classList.remove('active');
        if (link.getAttribute('href') === `#${current}`) {
            link.classList.add('active');
        }
    });
}

// Smooth Scrolling
function initSmoothScrolling() {
    const links = document.querySelectorAll('a[href^="#"]');
    
    links.forEach(link => {
        link.addEventListener('click', function(e) {
            e.preventDefault();
            
            const targetId = this.getAttribute('href');
            const targetSection = document.querySelector(targetId);
            
            if (targetSection) {
                const offsetTop = targetSection.offsetTop - 76; // Account for fixed navbar
                
                window.scrollTo({
                    top: offsetTop,
                    behavior: 'smooth'
                });
            }
        });
    });
}

// Back to Top Button
function initBackToTop() {
    const backToTopBtn = document.getElementById('backToTop');
    
    if (backToTopBtn) {
        // Show/hide button based on scroll position
        window.addEventListener('scroll', function() {
            if (window.pageYOffset > 300) {
                backToTopBtn.classList.add('show');
            } else {
                backToTopBtn.classList.remove('show');
            }
        });

        // Scroll to top when clicked
        backToTopBtn.addEventListener('click', function() {
            window.scrollTo({
                top: 0,
                behavior: 'smooth'
            });
        });
    }
}

// Contact Form
function initContactForm() {
    const contactForm = document.querySelector('.contact-form');
    
    if (contactForm) {
        contactForm.addEventListener('submit', function(e) {
            e.preventDefault();
            
            const formData = new FormData(this);
            const data = Object.fromEntries(formData);
            
            // Validate form
            if (!validateContactForm(data)) {
                return;
            }
            
            // Simulate form submission
            submitContactForm(data);
        });
    }
}

function validateContactForm(data) {
    const errors = [];
    
    if (!data.name || data.name.trim().length < 2) {
        errors.push('يرجى إدخال اسم صحيح (أكثر من حرفين)');
    }
    
    if (!data.email || !isValidEmail(data.email)) {
        errors.push('يرجى إدخال بريد إلكتروني صحيح');
    }
    
    if (!data.subject || data.subject.trim().length < 3) {
        errors.push('يرجى إدخال موضوع الرسالة (أكثر من 3 أحرف)');
    }
    
    if (!data.message || data.message.trim().length < 10) {
        errors.push('يرجى إدخال رسالة (أكثر من 10 أحرف)');
    }
    
    if (errors.length > 0) {
        showNotification(errors.join('<br>'), 'danger');
        return false;
    }
    
    return true;
}

function submitContactForm(data) {
    // Show loading state
    const submitBtn = document.querySelector('.contact-form button[type="submit"]');
    const originalText = submitBtn.innerHTML;
    
    submitBtn.innerHTML = '<i class="bi bi-hourglass-split me-2"></i>جارٍ الإرسال...';
    submitBtn.disabled = true;
    
    // Simulate API call
    setTimeout(() => {
        // Reset button
        submitBtn.innerHTML = originalText;
        submitBtn.disabled = false;
        
        // Show success message
        showNotification('تم إرسال رسالتك بنجاح! سنتواصل معك قريباً.', 'success');
        
        // Reset form
        document.querySelector('.contact-form').reset();
        
        // Log submission (in real app, send to server)
        console.log('Contact form submitted:', data);
        
    }, 2000);
}

// Animations
function initAnimations() {
    // Add entrance animations to elements
    const animateElements = document.querySelectorAll('.feature-card, .service-card, .portfolio-item');
    
    // Intersection Observer for scroll animations
    const observerOptions = {
        threshold: 0.1,
        rootMargin: '0px 0px -50px 0px'
    };

    const observer = new IntersectionObserver(function(entries) {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.style.opacity = '1';
                entry.target.style.transform = 'translateY(0)';
                
                // Add pulse animation to service icons
                const serviceIcon = entry.target.querySelector('.service-icon');
                if (serviceIcon) {
                    serviceIcon.classList.add('animate-pulse');
                }
            }
        });
    }, observerOptions);

    // Observe elements if AOS is not available
    if (typeof AOS === 'undefined') {
        animateElements.forEach(el => {
            el.style.opacity = '0';
            el.style.transform = 'translateY(30px)';
            el.style.transition = 'opacity 0.6s ease, transform 0.6s ease';
            observer.observe(el);
        });
    }
}

// Performance Monitoring
function initPerformanceMonitoring() {
    // Monitor page load performance
    window.addEventListener('load', function() {
        const loadTime = performance.now();
        console.log(`⚡ تم تحميل الصفحة في ${Math.round(loadTime)} مللي ثانية`);
        
        // Monitor navigation timing
        if (performance.getEntriesByType) {
            const navigationEntries = performance.getEntriesByType('navigation')[0];
            if (navigationEntries) {
                const metrics = {
                    'DNS Lookup': navigationEntries.domainLookupEnd - navigationEntries.domainLookupStart,
                    'TCP Connection': navigationEntries.connectEnd - navigationEntries.connectStart,
                    'First Byte': navigationEntries.responseStart - navigationEntries.requestStart,
                    'DOM Interactive': navigationEntries.domInteractive - navigationEntries.navigationStart,
                    'Page Complete': navigationEntries.loadEventEnd - navigationEntries.navigationStart
                };
                
                console.table(metrics);
            }
        }
    });
}

// Utility Functions
function isValidEmail(email) {
    const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    return emailRegex.test(email);
}

function showNotification(message, type = 'info') {
    // Remove existing notifications
    const existingNotifications = document.querySelectorAll('.custom-notification');
    existingNotifications.forEach(notification => notification.remove());

    // Create notification element
    const notification = document.createElement('div');
    notification.className = `custom-notification alert alert-${type} alert-dismissible fade show`;
    notification.style.cssText = `
        position: fixed;
        top: 20px;
        right: 20px;
        z-index: 10000;
        max-width: 400px;
        box-shadow: 0 0.5rem 1rem rgba(0, 0, 0, 0.15);
        border: none;
        border-radius: 0.5rem;
    `;
    
    notification.innerHTML = `
        <div class="d-flex align-items-center">
            <i class="bi bi-${getBootstrapIcon(type)} me-2"></i>
            <div>${message}</div>
            <button type="button" class="btn-close ms-auto" data-bs-dismiss="alert"></button>
        </div>
    `;

    document.body.appendChild(notification);

    // Auto remove after 5 seconds
    setTimeout(() => {
        if (notification.parentNode) {
            const alert = new bootstrap.Alert(notification);
            alert.close();
        }
    }, 5000);
}

function getBootstrapIcon(type) {
    const icons = {
        'success': 'check-circle',
        'danger': 'exclamation-triangle',
        'warning': 'exclamation-triangle',
        'info': 'info-circle',
        'primary': 'info-circle'
    };
    return icons[type] || 'info-circle';
}

// Theme Management
function initThemeToggle() {
    const themeToggle = document.getElementById('themeToggle');
    
    if (themeToggle) {
        themeToggle.addEventListener('click', function() {
            const currentTheme = document.documentElement.getAttribute('data-bs-theme');
            const newTheme = currentTheme === 'dark' ? 'light' : 'dark';
            
            document.documentElement.setAttribute('data-bs-theme', newTheme);
            localStorage.setItem('theme', newTheme);
            
            // Update icon
            const icon = themeToggle.querySelector('i');
            icon.className = newTheme === 'dark' ? 'bi bi-sun' : 'bi bi-moon';
        });
        
        // Load saved theme
        const savedTheme = localStorage.getItem('theme') || 'light';
        document.documentElement.setAttribute('data-bs-theme', savedTheme);
    }
}

// Newsletter Subscription
function initNewsletterForm() {
    const newsletterForm = document.querySelector('.newsletter-form');
    
    if (newsletterForm) {
        const emailInput = newsletterForm.querySelector('input[type="email"]');
        const submitBtn = newsletterForm.querySelector('button');
        
        submitBtn.addEventListener('click', function(e) {
            e.preventDefault();
            
            const email = emailInput.value.trim();
            
            if (!email || !isValidEmail(email)) {
                showNotification('يرجى إدخال بريد إلكتروني صحيح', 'danger');
                return;
            }
            
            // Simulate subscription
            const originalText = submitBtn.textContent;
            submitBtn.textContent = 'جارٍ الاشتراك...';
            submitBtn.disabled = true;
            
            setTimeout(() => {
                submitBtn.textContent = originalText;
                submitBtn.disabled = false;
                emailInput.value = '';
                showNotification('تم الاشتراك في النشرة البريدية بنجاح!', 'success');
            }, 1500);
        });
    }
}

// Initialize additional features when page is ready
document.addEventListener('DOMContentLoaded', function() {
    initThemeToggle();
    initNewsletterForm();
});

// Handle window resize
let resizeTimer;
window.addEventListener('resize', function() {
    clearTimeout(resizeTimer);
    resizeTimer = setTimeout(function() {
        // Reinitialize AOS on resize if needed
        if (typeof AOS !== 'undefined') {
            AOS.refresh();
        }
    }, 250);
});

// Service Worker Registration (for PWA capabilities)
if ('serviceWorker' in navigator) {
    window.addEventListener('load', function() {
        navigator.serviceWorker.register('/sw.js')
            .then(function(registration) {
                console.log('ServiceWorker registered successfully');
            })
            .catch(function(error) {
                console.log('ServiceWorker registration failed');
            });
    });
}

// Console welcome message
console.log(`
%c🚀 مرحباً بك في {{ project_name }}!
%c📱 موقع متجاوب ومتطور
%c💻 تم إنشاؤه باستخدام Bootstrap 5 و Project Template Generator
%c🎨 للمزيد من المعلومات، تفضل بزيارة موقعنا
`, 
'color: #0d6efd; font-size: 16px; font-weight: bold;',
'color: #198754; font-size: 14px;',
'color: #6c757d; font-size: 12px;',
'color: #ffc107; font-size: 12px;'
);