const profilContent = document.querySelector('.profil-content')
const balisesH2 = document.querySelectorAll("div h2")




const personnalInfo =  document.querySelectorAll("div h2.personnal")
const relatingToProperty =  document.querySelectorAll("div h2.relating-to-property")

const contentInfo = document.querySelectorAll(".information")


balisesH2.forEach(element => {
    element.addEventListener('click', () =>{


        personnalInfo.forEach(pi => {
            // pi pour personnalInfo

            console.log(pi.classList)
            pi.classList.toggle('is-selected')
            pi.classList.toggle('is-not-selected')
        });


        relatingToProperty.forEach(rtp => {
            // rtp pour relatingToProperty
            rtp.classList.toggle('is-selected')
            rtp.classList.toggle('is-not-selected')
        });


        contentInfo.forEach(subElement => {
            subElement.classList.toggle('hide')
        })
    })

});




const afficheInfo = document.querySelectorAll('.afficheInfo')
const ulInfo =  document.querySelectorAll('.profil-content .property-information .information-sub ul')
const premiereInfo =  document.querySelectorAll('.profil-content .property-information .information-sub:nth-child(1) ul')

window.addEventListener('load', function(e){
    premiereInfo.forEach(e  =>{
        e.classList.toggle('hide')
    })
})



afficheInfo.forEach(element => {
    element.addEventListener('click', function(e){
        const id = element.id 

        const dropdown = document.querySelector('.' + id)


        dropdown.classList.toggle('hide')



        // premiereInfo.forEach(e  =>{
        //     e.classList.toggle('hide')
        // })
    })    
})

/*
*/
// const iconeAffcicheInfo = document.querySelectorAll('.afficheInfo .icone svg')
// let firstIconeAfficheInfo = document.querySelector('.afficheInfo:nth-child(1) .icone svg')
// console.log(firstIconeAfficheInfo)


/*
afficheInfo.forEach(element => {
    element.addEventListener('click', function(e){
        const id = element.id 

        const dropdown = document.querySelector('.' + id)
        ulInfo.forEach(el => el.classList.add('hide'))
        dropdown.classList.toggle('hide')


        // premiereInfo.classList.toggle('hide')
    })
})

*/
