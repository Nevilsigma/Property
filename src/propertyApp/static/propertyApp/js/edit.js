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



/**
 * Suppression des images
 */
let deleteImg = document.querySelector('#image-clear_id')
let deleteImg2 = document.querySelector('#image2-clear_id')
let deleteImg3 = document.querySelector('#image3-clear_id')
let deleteImg4 = document.querySelector('#image4-clear_id')

function deleteImgFunction(e){
    e.preventDefault()
    alert('ça marche')
    
}


// deleteImg.addEventListener('click', deleteImgFunction)
// deleteImg2.addEventListener('click', deleteImgFunction)
// deleteImg3.addEventListener('click', deleteImgFunction)
// deleteImg4.addEventListener('click', deleteImgFunction)



/* Insertion des images par click ou drag and drop */

// Sélection de toutes les block 4 d'insertion
const insertonBlock = document.querySelectorAll('.insertion')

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
    profilePic.src = URL.createObjectURL(inputFile.files[0])
    document.querySelector('#insert_1').style.border = 'solid 2px black'
}

inputFile2.onchange = function(){
    profilePic2.src = URL.createObjectURL(inputFile2.files[0])
    document.querySelector('#insert_2').style.border = 'solid 2px black'
}

inputFile3.onchange = function(){
    profilePic3.src = URL.createObjectURL(inputFile3.files[0])
    document.querySelector('#insert_3').style.border = 'solid 2px black'
}

inputFile4.onchange = function(){
    profilePic4.src = URL.createObjectURL(inputFile4.files[0])
    document.querySelector('#insert_4').style.border = 'solid 2px black'
}


/* Si on clique sur l'icone, il change la couleur afin de confirmer 
    que la suppression est en cours ou pas
*/
const clearImageContainer1 = document.querySelector("#clear-img-1")
const clearImageContainer2 = document.querySelector("#clear-img-2")
const clearImageContainer3 = document.querySelector("#clear-img-3")
const clearImageContainer4 = document.querySelector("#clear-img-4")


const clearLabel = document.querySelectorAll(".clear-img label");

console.log(clearLabel);

clearLabel.forEach(label => {
    label.addEventListener("click", function() {
        console.log(label);

        label.classList.toggle('is-clicked')

        // const img = label.parentElement.previousElementSibling;
        // img.src = "{% static 'propertyApp/images/empty.png' %}";
    });
    
});

// const clearImage1 = document.querySelector("#clear-img-1 label")
// const clearImage2 = document.querySelector("#clear-img-2 label")
// const clearImage3 = document.querySelector("#clear-img-3 label")
// const clearImage4 = document.querySelector("#clear-img-4 label")


// clearImage1.addEventListener('click', (e)=>{
//     clearImageContainer1.classList.toggle('is-clicked')
// })

// clearImage2.addEventListener('click', (e)=>{
//     clearImageContainer2.classList.toggle('is-clicked')
// })

// clearImage3.addEventListener('click', (e)=>{
//     clearImageContainer3.classList.toggle('is-clicked')
// })

// clearImage4.addEventListener('click', (e)=>{
//     clearImageContainer4.classList.toggle('is-clicked')
// })
    


const price = document.querySelector('#id_price')
const priceValue = document.querySelector('#id_price').value 

price.addEventListener('change', function(e){
    if(document.querySelector('#id_price').value  > 999999999999){
        alert('Vous ne pouvez pas entrer plus 999 999 999 999')
    }
})

