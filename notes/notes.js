const menu = document.querySelector('.course-menu');
const narrow = matchMedia('(max-width: 760px)');
const adjustMenu = () => { menu.open = !narrow.matches; };
adjustMenu();
narrow.addEventListener('change', adjustMenu);
