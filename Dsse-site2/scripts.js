var data_bs_theme;

function myfunc() {
    alert( 'Тут будет ссылка на страницу с подробным описанием' );
}

function myfunc2() {
    confirm ( 'Ты пидарас?');
}

var containerElement = document.querySelector('.effect-to-right1');
var containerElement2 = document.querySelector('.effect-to-right2');
var containerElement3 = document.querySelector('.effect-to-right3');
var containerElement4 = document.querySelector('.effect-to-right4');
var containerElement5 = document.querySelector('.effect-to-right5');
var containerElement6 = document.querySelector('.effect-to-right6');
var containerElement7 = document.getElementById('DDel')
var containerElement8 = document.getElementById('DDel2')

function sleep(ms) {
    return new Promise(resolve => setTimeout(resolve, ms));
  }


function onmouseenter7(event) {
    containerElement7.setAttribute('aria-expanded', true);
    containerElement7.classList.add("show");
    containerElement8.classList.add("show");
    console.log('Дропдаун работает');
}




function onmouseleave1(event) {
    containerElement.style.transition = 'all 0.5s ease';
    containerElement.style.transform = 'translate(100%, 0%)';
    containerElement.style.opacity = 1;
    console.log('AAAAAA');
    sleep(500).then(() => {
        containerElement.style.transition = 'all 0s ease';
        containerElement.style.transform = 'translate(-100%, 0%)';
        containerElement.style.opacity = 1;
    });
}

function onmouseenter1(event) {
    containerElement.style.top = '0';
    containerElement.style.left = '0px';
    containerElement.style.transition = 'all 0.5s ease';
    containerElement.style.transform = 'translate(0%, 0%)';
    containerElement.style.opacity = 1;
}


function onmouseleave2(event) {
    containerElement2.style.transition = 'all 0.5s ease';
    containerElement2.style.transform = 'translate(100%, 0%)';
    containerElement2.style.opacity = 1;
    console.log('AAAAAA');
    sleep(500).then(() => {
        containerElement2.style.transition = 'all 0s ease';
        containerElement2.style.transform = 'translate(-100%, 0%)';
        containerElement2.style.opacity = 1;
    });
}

function onmouseenter2(event) {
    containerElement2.style.top = '0';
    containerElement2.style.left = '0px';
    containerElement2.style.transition = 'all 0.5s ease';
    containerElement2.style.transform = 'translate(0%, 0%)';
    containerElement2.style.opacity = 1;
}

function onmouseleave3(event) {
    containerElement3.style.transition = 'all 0.5s ease';
    containerElement3.style.transform = 'translate(100%, 0%)';
    containerElement3.style.opacity = 1;
    console.log('AAAAAA');
    sleep(500).then(() => {
        containerElement3.style.transition = 'all 0s ease';
        containerElement3.style.transform = 'translate(-100%, 0%)';
        containerElement3.style.opacity = 1; 
    });
}

function onmouseenter3(event) {
    containerElement3.style.top = '0';
    containerElement3.style.left = '0px';
    containerElement3.style.transition = 'all 0.5s ease';
    containerElement3.style.transform = 'translate(0%, 0%)';
    containerElement3.style.opacity = 1;
}


function onmouseleave4(event) {
    containerElement4.style.transition = 'all 0.5s ease';
    containerElement4.style.transform = 'translate(100%, 0%)';
    containerElement4.style.opacity = 1;
    console.log('AAAAAA');
    sleep(500).then(() => {
        containerElement4.style.transition = 'all 0s ease';
        containerElement4.style.transform = 'translate(-100%, 0%)';
        containerElement4.style.opacity = 1;
    });
}

function onmouseenter4(event) {
    containerElement4.style.top = '0';
    containerElement4.style.left = '0px';
    containerElement4.style.transition = 'all 0.5s ease';
    containerElement4.style.transform = 'translate(0%, 0%)';
    containerElement4.style.opacity = 1;
}




function onmouseleave5(event) {
    containerElement5.style.transition = 'all 0.5s ease';
    containerElement5.style.transform = 'translate(100%, 0%)';
    containerElement5.style.opacity = 1;
    console.log('AAAAAA');
    sleep(500).then(() => {
        containerElement5.style.transition = 'all 0s ease';
        containerElement5.style.transform = 'translate(-100%, 0%)';
        containerElement5.style.opacity = 1; 
    });
}

function onmouseenter5(event) {
    containerElement5.style.top = '0';
    containerElement5.style.left = '0px';
    containerElement5.style.transition = 'all 0.5s ease';
    containerElement5.style.transform = 'translate(0%, 0%)';
    containerElement5.style.opacity = 1;
}


function onmouseleave6(event) {
    containerElement6.style.transition = 'all 0.5s ease';
    containerElement6.style.transform = 'translate(100%, 0%)';
    containerElement6.style.opacity = 1;
    console.log('AAAAAA');
    sleep(500).then(() => {
        containerElement6.style.transition = 'all 0s ease';
        containerElement6.style.transform = 'translate(-100%, 0%)';
        containerElement6.style.opacity = 1;
    });
}

function onmouseenter6(event) {
    containerElement6.style.top = '0';
    containerElement6.style.left = '0px';
    containerElement6.style.transition = 'all 0.5s ease';
    containerElement6.style.transform = 'translate(0%, 0%)';
    containerElement6.style.opacity = 1;
}