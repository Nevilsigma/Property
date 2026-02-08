const inputs = document.querySelectorAll('input')
inputs.forEach((input) => {
    input.addEventListener('mousedown', function(){
        // alert('ça marche')
        input.style.border = 'none'
        input.style.borderBottom = 'solid 2px #fff'
        input.style.outline = 'none'
    })
});



const firstEye = document.querySelector(".eye_1")
const secondEye = document.querySelector(".eye_2")


firstEye.addEventListener('click', function(e){
    document.querySelector('#password').type =  "text"

    document.querySelector(".eye_1").style.display = 'none'
    document.querySelector(".eye_2").style.display = 'block'
})

secondEye.addEventListener('click', function(e){
    document.querySelector('#password').type =  "password"

    document.querySelector(".eye_2").style.display = 'none'
    document.querySelector(".eye_1").style.display = 'block'
})
