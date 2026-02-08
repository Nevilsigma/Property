const firstEye = document.querySelector(".eye_1");
const secondEye = document.querySelector(".eye_2");
const thirdEye = document.querySelector(".eye_3"); 
const fourthEye = document.querySelector(".eye_4");



// Le 1er et le 2e oeil
// pour le champ de confirmation de mot de passe
firstEye.addEventListener('click', function(e){
    document.querySelector('#id_password').type =  "text"

    document.querySelector(".eye_1").style.display = 'none'
    document.querySelector(".eye_2").style.display = 'block'
})

secondEye.addEventListener('click', function(e){
    document.querySelector('#id_password').type =  "password"

    document.querySelector(".eye_2").style.display = 'none'
    document.querySelector(".eye_1").style.display = 'block'
})


// Le 3e et le 4e oeil
// pour le champ de confirmation de mot de passe
thirdEye.addEventListener('click', function(e){
    document.querySelector('#id_confirm_password').type =  "text"

    document.querySelector(".eye_3").style.display = 'none'
    document.querySelector(".eye_4").style.display = 'block'
})

fourthEye.addEventListener('click', function(e){
    document.querySelector('#id_confirm_password').type =  "password"

    document.querySelector(".eye_4").style.display = 'none'
    document.querySelector(".eye_3").style.display = 'block'
})