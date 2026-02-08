/**
 *  J'empêche les input de type number d'avoir une valeur inférieur à 0
*/

const inputsNumber = document.querySelectorAll('input[type=number]')

inputsNumber.forEach((element) =>{
    let inputsNumberValue = element.value ? element.value : 0

    element.addEventListener('input', function(){
        console.log(element.value)
        if(element.value < 0){
            element.value = inputsNumberValue
        }
    })
})




/* Insertion des images par click ou drag and drop */

// Sélection de toutes les block 4 d'insertion

// Sélection des input file
let inputFile = document.querySelector("#id_image");
let inputFile2 = document.querySelector("#id_image2");
let inputFile3 = document.querySelector("#id_image3");
let inputFile4 = document.querySelector("#id_image4");


// Sélection de l'image
let profilePic = document.getElementById("profile-pic");
let profilePic2 = document.getElementById("profile-pic2");
let profilePic3 = document.getElementById("profile-pic3");
let profilePic4 = document.getElementById("profile-pic4");


// Les fonctions d'insertion
inputFile.onchange = function(){

    const dragText = document.querySelectorAll('#insert_1 .drag-text')

    dragText.forEach(element => {
        element.style.display = 'none'
    });


    profilePic.src = URL.createObjectURL(inputFile.files[0])
    document.querySelector('#insert_1').style.border = 'solid 2px black'
}

inputFile2.onchange = function(){
    const dragText = document.querySelectorAll('#insert_2 .drag-text')

    dragText.forEach(element => {
        element.style.display = 'none'
    });
    
    profilePic2.src = URL.createObjectURL(inputFile2.files[0])
    document.querySelector('#insert_2').style.border = 'solid 2px black'
}

inputFile3.onchange = function(){
    const dragText = document.querySelectorAll('#insert_3 .drag-text')

    dragText.forEach(element => {
        element.style.display = 'none'
    });


    profilePic3.src = URL.createObjectURL(inputFile3.files[0])
    document.querySelector('#insert_3').style.border = 'solid 2px black'
}

inputFile4.onchange = function(){
    const dragText = document.querySelectorAll('#insert_4 .drag-text')

    dragText.forEach(element => {
        element.style.display = 'none'
    });


    profilePic4.src = URL.createObjectURL(inputFile4.files[0])
    document.querySelector('#insert_4').style.border = 'solid 2px black'
}

const price = document.querySelector('#id_price')
const priceValue = document.querySelector('#id_price').value 

price.addEventListener('change', function(e){
    if(document.querySelector('#id_price').value  > 999999999999){
        alert('Vous ne pouvez pas entrer plus 999 999 999 999')
    }
})




/**************** Select Dropdown With Search Option *************************** */
/*
const selectBox = document.querySelector('.select-box')
const selectOption = document.querySelector('.select-option')
const idClient = document.querySelector('#id_client')
const optionSearch = document.querySelector('#optionSearch')
const options = document.querySelector('.options')
const optionsList = document.querySelectorAll('.options li')

selectOption.addEventListener('click', function(){
    selectBox.classList.toggle('active')
})

optionsList.forEach(li => {
    li.addEventListener('click', function(){
        console.log(li.innerText)

        idClient.value = li.innerText;
        selectBox.classList.remove('active')
    })

})


optionSearch.addEventListener('keyup', (e) =>{
    let optionSearchValue = optionSearch.value



    console.log(optionSearchValue)
})
*/