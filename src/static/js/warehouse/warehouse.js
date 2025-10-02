document.addEventListener('DOMContentLoaded', function () {

    // Отображает зеленым выбранную страницу в меню
    const currentPath = window.location.pathname;
    const navLinks = document.querySelectorAll('.nav-menu a');

    navLinks.forEach(link => {

        const linkHref = link.getAttribute('href');
        
        if (linkHref === currentPath) {
            link.classList.add('active');
        }
    });



});