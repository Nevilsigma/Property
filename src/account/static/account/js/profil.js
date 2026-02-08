// const toggleBtn = document.querySelector('.toggle');

// toggleBtn.addEventListener('click', function(e){
//     // alert('ça marche')

//     document.querySelector("header nav").style.display = 'none'
// })


// Le changement d'image
let inputFile = document.querySelector("#id_image");
let profilePic = document.querySelector("#profile-pic");

inputFile.onchange = function(){
    profilePic.src = URL.createObjectURL(inputFile.files[0])
}





// Le code qui ouvre le modal
const showModalInfo = document.querySelector('.show-modal-image')
const opacityBlock = document.querySelector('.opacity-of-container')
const modalImage = document.querySelector('.modal-img')


const clearImage = document.querySelector(".clear-img label")
const clearImageContainer = document.querySelector(".clear-img")

const closeModalIcon = document.querySelector('.close-modal-icon')


showModalInfo.addEventListener('click', function(e){
    opacityBlock.classList.add('visible')
    modalImage.classList.add('visible')

    /* Si on clique sur l'icone, il change la couleur afin de confirmer 
        que la suppression est en cours ou pas
    */
    clearImage.addEventListener('click', (e)=>{
        clearImageContainer.classList.toggle('is-clicked')
    })

    // Si on clique dans la zone sombre, il ferme le modal
    opacityBlock.addEventListener('click', (e)=>{
        opacityBlock.classList.remove('visible')
        modalImage.classList.remove('visible')
    })


    // Si on clique sur l'icone de fermeture du modal, il ferme le modal
    closeModalIcon.addEventListener('click', (e)=>{
        opacityBlock.classList.remove('visible')
        modalImage.classList.remove('visible')
    })
})





/*
    function changeImage(event) {
        const file = event.target.files[0];
        const reader = new FileReader();

        reader.onloadend = function () {
            const profileImage = document.getElementById('profileImage');
            profileImage.src = reader.result;
        };

        if (file) {
            reader.readAsDataURL(file);
        }
    }
*/

