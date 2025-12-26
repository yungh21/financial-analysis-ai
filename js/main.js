// ============================================
// 네비게이션 메뉴 토글
// ============================================
const navToggle = document.getElementById('navToggle');
const navMenu = document.getElementById('navMenu');
const navLinks = document.querySelectorAll('.nav-link');

// 햄버거 메뉴 토글
navToggle.addEventListener('click', () => {
    navToggle.classList.toggle('active');
    navMenu.classList.toggle('active');
});

// 메뉴 링크 클릭 시 메뉴 닫기
navLinks.forEach(link => {
    link.addEventListener('click', () => {
        navToggle.classList.remove('active');
        navMenu.classList.remove('active');
    });
});

// ============================================
// 스크롤 시 네비게이션 바 스타일 변경
// ============================================
const navbar = document.getElementById('navbar');

window.addEventListener('scroll', () => {
    if (window.scrollY > 50) {
        navbar.classList.add('scrolled');
    } else {
        navbar.classList.remove('scrolled');
    }
});

// ============================================
// 부드러운 스크롤
// ============================================
document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function (e) {
        e.preventDefault();
        const target = document.querySelector(this.getAttribute('href'));
        
        if (target) {
            const offsetTop = target.offsetTop - 70; // 네비게이션 바 높이 고려
            window.scrollTo({
                top: offsetTop,
                behavior: 'smooth'
            });
        }
    });
});

// ============================================
// 스크롤 애니메이션 (Intersection Observer)
// ============================================
const observerOptions = {
    threshold: 0.1,
    rootMargin: '0px 0px -50px 0px'
};

const observer = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
        if (entry.isIntersecting) {
            entry.target.classList.add('visible');
        }
    });
}, observerOptions);

// 애니메이션을 적용할 요소들 선택
const animateElements = document.querySelectorAll('.skill-card, .project-card, .experience-item, .about-content, .coffeechat-content, .contact-content');

animateElements.forEach(el => {
    el.classList.add('fade-in');
    observer.observe(el);
});

// ============================================
// 연락처 폼 유효성 검사
// ============================================
const contactForm = document.getElementById('contactForm');

if (contactForm) {
    contactForm.addEventListener('submit', (e) => {
    e.preventDefault();
    
    const name = document.getElementById('name').value.trim();
    const email = document.getElementById('email').value.trim();
    const message = document.getElementById('message').value.trim();
    
    // 기본 유효성 검사
    if (!name || !email || !message) {
        alert('모든 필드를 입력해주세요.');
        return;
    }
    
    // 이메일 형식 검사
    const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    if (!emailRegex.test(email)) {
        alert('올바른 이메일 주소를 입력해주세요.');
        return;
    }
    
    // 성공 메시지 (실제로는 서버로 전송)
    alert('메시지가 성공적으로 전송되었습니다!');
    contactForm.reset();
    });
}

// ============================================
// 커피챗 폼 유효성 검사
// ============================================
const coffeechatForm = document.getElementById('coffeechatForm');

if (coffeechatForm) {
    coffeechatForm.addEventListener('submit', (e) => {
    e.preventDefault();
    
    const name = document.getElementById('coffeechat-name').value.trim();
    const email = document.getElementById('coffeechat-email').value.trim();
    const message = document.getElementById('coffeechat-message').value.trim();
    
    // 기본 유효성 검사
    if (!name || !email || !message) {
        alert('모든 필드를 입력해주세요.');
        return;
    }
    
    // 이메일 형식 검사
    const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    if (!emailRegex.test(email)) {
        alert('올바른 이메일 주소를 입력해주세요.');
        return;
    }
    
    // 성공 메시지 (실제로는 서버로 전송)
    alert('커피챗 문의가 성공적으로 전송되었습니다! 곧 연락드리겠습니다.');
    coffeechatForm.reset();
    });
}

// ============================================
// 페이지 로드 시 초기화
// ============================================
document.addEventListener('DOMContentLoaded', () => {
    // Hero 섹션은 이미 보이므로 즉시 애니메이션 적용
    const heroContent = document.querySelector('.hero-content');
    if (heroContent) {
        heroContent.style.opacity = '1';
    }
    
    // 스크롤 위치에 따라 네비게이션 바 스타일 초기화
    if (window.scrollY > 50) {
        navbar.classList.add('scrolled');
    }
});

// ============================================
// 모바일 메뉴 외부 클릭 시 닫기
// ============================================
document.addEventListener('click', (e) => {
    const isClickInsideNav = navMenu.contains(e.target) || navToggle.contains(e.target);
    
    if (!isClickInsideNav && navMenu.classList.contains('active')) {
        navToggle.classList.remove('active');
        navMenu.classList.remove('active');
    }
});

// ============================================
// 리사이즈 시 모바일 메뉴 자동 닫기
// ============================================
let resizeTimer;
window.addEventListener('resize', () => {
    clearTimeout(resizeTimer);
    resizeTimer = setTimeout(() => {
        // 데스크톱 크기에서 모바일 메뉴 닫기
        if (window.innerWidth >= 768) {
            navToggle.classList.remove('active');
            navMenu.classList.remove('active');
        }
    }, 250);
});

