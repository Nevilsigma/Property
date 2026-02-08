/*const input_is_active = document.querySelector("#id_is_active")
const  btn_is_active = document.querySelector('.on-or-off')
const form = document.querySelector('.is_active_form')

input_is_active.addEventListener('click', function(e){
    
    console.log("ça marche")
    form.submit()

})*/


const input_is_active = document.querySelectorAll(".is_active")

input_is_active.forEach(element =>{
    element.addEventListener('click', function(e){
        const id = element.id     
        const form = document.querySelector('.' + id)

        form.submit()
    })
})













const infoBtn = document.querySelectorAll('.show-modal-info')
const modalInfo = document.querySelectorAll('.modal')
const closeModalInfo = document.querySelectorAll('.close-modal-info-icon')
const opacityBlock = document.querySelector('.opacity-of-container')


infoBtn.forEach(element =>{
    // console.log('element : ',  element.id)

    element.addEventListener('click', function(e){
        e.preventDefault()
        e.stopPropagation()

        const id = element.id     
        const modal = document.querySelector('.' + id)
        console.log(modal)
        console.log(id)



        // Je fais apparaître le modal
        modal.style.opacity = '1'
        modal.style.zIndex = '2'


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





// Le pop up de suppression
const deleteBtn = document.querySelectorAll('.delete-btn')
const modalDelete = document.querySelectorAll('.modal-delete')
const cancelBtn = document.querySelectorAll('.cancel')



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

        // Je fait apparaître la zone un peu assombri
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


document.querySelector('.reset_search').addEventListener('click', function(e){
    e.preventDefault()
    e.stopPropagation()

    window.location.href = window.location.origin + '/account/list_members/'
})