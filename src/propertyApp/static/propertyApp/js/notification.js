// <!-- Le script qui permet de supprimer plusieurs notifs d'un coup !! -->

// Select all checkboxes
const selectAll = document.getElementById('select_all');
const btn_delete_multiple_notifications = document.querySelector('.btn_delete_multiple_notifications');
const btn_delete_single_notification = document.querySelector('.btn_delete_single_notification');
const checkboxes = document.querySelectorAll('input[name="checkbox"]');
const opacity_zone = document.querySelector('.opacity_zone');


selectAll.addEventListener('change', function() {
    checkboxes.forEach(checkbox => {
        checkbox.checked = selectAll.checked;
        btn_delete_multiple_notifications.classList.toggle('hide', !selectAll.checked);
    });
    // Toggle the opacity zone visibility
    opacity_zone.classList.toggle('hide', !selectAll.checked);

    opacity_zone.addEventListener('click', function() {
        selectAll.checked = false;
        btn_delete_multiple_notifications.classList.add('hide');
        checkboxes.forEach(checkbox => {
            checkbox.checked = false;
        });

        opacity_zone.classList.add('hide');
    });
});

// Check if all checkboxes are checked
checkboxes.forEach(checkbox => {
    checkbox.addEventListener('change', function() {
        if (!this.checked) {
            selectAll.checked = false;
            btn_delete_multiple_notifications.classList.toggle('hide', !selectAll.checked);
        } 
        else if (Array.from(checkboxes).every(checkbox => checkbox.checked)) {
            selectAll.checked = true;
            btn_delete_multiple_notifications.classList.toggle('hide', !selectAll.checked);
        }
    });
});


// <!-- Le script qui permet de supprimer une seule notif -->

const selectedOne = document.querySelectorAll('.selected-one')


selectedOne.forEach(one_checkbox => {
    one_checkbox.addEventListener('change', function() {
        const id = one_checkbox.id
        const btn_deleted_single_notif_container = document.querySelector('.' +id)
        btn_deleted_single_notif_container.classList.toggle('hide',  selectAll.checked);
    });
});


// <!-- Le script qui gère l'affichage d'un message marqué comme lue -->

const first_star_icon = document.querySelectorAll('.first_star_icon');
const second_star_icon = document.querySelectorAll('.second_star_icon');

first_star_icon.forEach(svg => {
    svg.addEventListener('click', function() {
        const id = svg.id
        const opposite_svg = document.querySelector('.' + id)

        opposite_svg.classList.toggle('hide');
        svg.classList.toggle('hide');
    });
});

second_star_icon.forEach(svg => {
    svg.addEventListener('click', function() {
        const id = svg.id
        const opposite_svg = document.querySelector('.' + id)

        opposite_svg.classList.toggle('hide');
        svg.classList.toggle('hide');
    });
});