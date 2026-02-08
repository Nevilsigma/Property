const toggleBtn = document.querySelector('#toggle');
const sidebar = document.querySelector(".sidebar")

const sidebarNav = document.querySelector(".sidebar-nav")
const container = document.querySelector('.container')
const sidebarHeader = document.querySelector(".sidebar-header")
const secondContainerHeader = document.querySelector(".second-container .header")
const contentHeader =  document.querySelector(".content-header")




toggleBtn.addEventListener('click', function(e){
    // alert('ça marche')
    sidebar.classList.toggle('toggle')
    sidebarNav.classList.toggle('toggle')
    container.classList.toggle('toggle')


    sidebarHeader.classList.toggle('toggle')
    secondContainerHeader.classList.toggle('toggle')
    contentHeader.classList.toggle('toggle')

    // div.classList.toggle("visible")
})




// // Le loader au chargement de la page d'accueil
// let preloader = document.querySelector('.wrapper')

// window.addEventListener('load', function(e){
//     document.querySelector(".property-list").style.opacity = '0'
//     document.querySelector(".property-list").style.zIndex = '0'
   
//     setTimeout(function(){
//         preloader.style.display = "none"
//         document.querySelector(".property-list").style.opacity = '1'
//         document.querySelector(".property-list").style.zIndex = '1'
//     }, 2000)
// })

