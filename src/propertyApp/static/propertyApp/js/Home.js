// Le loader au chargement de la page d'accueil
let preloader = document.querySelector('.wrapper')
let propertyList = document.querySelector(".property-list")

window.addEventListener('load', function(e){
    propertyList.style.opacity = '0'
    propertyList.style.zIndex = '0'
   
    setTimeout(function(){
        preloader.style.display = "none"
        propertyList.style.opacity = '1'
        propertyList.style.zIndex = '1'
    }, 2000)
})






/* Modal de suppression */

const deleteBtn = document.querySelectorAll('.delete-btn')
const cancelBtn = document.querySelectorAll('.cancel')
const modalDelete = document.querySelectorAll('.modal-delete')
const opacityBlock = document.querySelector('.opacity-of-container')


deleteBtn.forEach(element => {
    // console.log('element : ',  element.id)
    element.addEventListener('click', function(e){
        e.preventDefault()
        e.stopPropagation()

        const id = element.id     
        const modal = document.querySelector('.' + id)
        console.log(modal)


        // Je fais apparaître le modal
        modal.style.opacity = '1'
        modal.style.zIndex = '2'

        // Je fait la zone un peu assombri
        opacityBlock.style.zIndex = '1'
        opacityBlock.style.display = 'block'


        // Si on clique dans la zone un peu assombri, il ferme le modal
        opacityBlock.addEventListener('click',closeModaldelete)

        cancelBtn.forEach(item => {
            item.addEventListener('click', closeModaldelete)
        })
        
        function closeModaldelete (e){
            e.stopPropagation()
            // Je refais disparaître le modal et la zone sombre

            modal.style.opacity = '-1000'
            modal.style.zIndex = '-1000'
       
            opacityBlock.style.zIndex = '0'
            opacityBlock.style.display = 'none'
        }
       
    })
});


/* Modal des détails */
const infoBtn = document.querySelectorAll('.show-modal-info')
const modalInfo = document.querySelectorAll('.modal')
const closeModalInfo = document.querySelectorAll('.close-modal-info-icon')


infoBtn.forEach(element =>{

    // console.log('element : ',  element.id)
    element.addEventListener('click', function(e){
        e.preventDefault()
        e.stopPropagation()

        const id = element.id     
        const modal = document.querySelector('.' + id)
        console.log(modal)
        


        // Je fais apparaître le modal
        modal.style.opacity = '1'
        modal.style.zIndex = '1000'

        // Je fait la zone un peu assombri
        opacityBlock.style.zIndex = '1'
        opacityBlock.style.display = 'block'


        // Si on clique dans la zone un peu assombri, il ferme le modal
        opacityBlock.addEventListener('click', function(e){
            e.stopPropagation()
                

            // Je refais disparaître le modal et la zone sombre

            modal.style.opacity = '-1000'
            modal.style.zIndex = '-1000'
       
            opacityBlock.style.zIndex = '0'
            opacityBlock.style.display = 'none'
        })


        // Je ferme le modal si on sur l'icone de fermeture du modal, bah, qu'il ferme le modal
        closeModalInfo.forEach(item => {
            item.addEventListener('click', function(e){
                e.stopPropagation()
                    
    
                // Je refais disparaître le modal et la zone sombre
    
                modal.style.opacity = '-1000'
                modal.style.zIndex = '-1000'
           
                opacityBlock.style.zIndex = '0'
                opacityBlock.style.display = 'none'
            })
        });      
    })
});




