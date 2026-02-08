/*Application des couleurs*/

// Fond 1 
const firstBackground = function(z){
    var a = getComputedStyle(z)
    var b = a.backgroundColor;
    
    document.querySelector('.infos').style.backgroundColor = b;
    document.querySelector('.statut-block').style.borderBottom= b + '150px solid';
   
    // J'enregistre la couleur du firstBackground dans le local storage
    localStorage.setItem('firstBackground', b)
}



// Fond 2
const secondBackground = function(z){
    var a = getComputedStyle(z)
    var b = a.backgroundColor;
    
    document.querySelector('.block-rendering-changes').style.backgroundColor = b;

    // J'enregistre la couleur du secondBackground dans le local storage
    localStorage.setItem('secondBackground', b)
}


// Texte 1
const firstText = function(z){
    var a = getComputedStyle(z)
    var b = a.backgroundColor;
    
    const infoTextTitles = document.querySelectorAll('.infos-text h4')
    const infoTextSpans = document.querySelectorAll('.infos-text span')
    
    infoTextTitles.forEach((element) => {
        element.style.color = b;
    });

    infoTextSpans.forEach((element) => {
        element.style.color = b;
    });
    
    document.querySelector('.infos-text h2').style.color = b;
    document.querySelector('#info-prix').style.color = "black"
    
    
    // J'enregistre la couleur du firstText dans le local storage
    localStorage.setItem('firstText', b)
}




// Statut texte
const statusText = function(z){
    var a = getComputedStyle(z)
    var b = a.backgroundColor;

    document.querySelector('.statut-text').style.color = b
    
    
    // J'enregistre la couleur du statusText dans le local storage
    localStorage.setItem('statusText', b)
}




// FondStatut
const fondStatut = function(z){
    var a = getComputedStyle(z)
    var b = a.backgroundColor

    document.querySelector('.statut-block').style.borderRight = b + '170px solid'
    
    // J'enregistre la couleur du fondStatut dans le local storage
    localStorage.setItem('fondStatut', b)
}



const printBtn = document.querySelector('#print')
printBtn.addEventListener('click', function(){
    print()
    // window.print()
    // alert('ça marche')
})

// Capture d'écran



const capturebtn = document.querySelector('#capture-btn')
capturebtn.addEventListener('click', function(){
    // e.preventDefault()

    // Là, il fait la capture d'écran d'un élément spécifique
    var captureElement = document.querySelector('#captureElement'); 

    html2canvas(captureElement)
    .then(canvas => {

        const a = document.createElement('a');
        const url = canvas.toDataURL('image/png');

        // imageInfo.toDataURL(profilePicInfo)
        
        
        a.setAttribute('download', 'preview.png');
        a.setAttribute('href', url);
        a.click();
    })
})


// capturebtn.addEventListener('dblclick', function(){
//     window.open(`http://127.0.0.1:8000/image_capture_page/${id}`)
// })
