$(document).ready(function() {
    let savedTheme = localStorage.getItem("theme")

    if (savedTheme === "dark")
    {
        $("html, #cardContainer").attr("data-bs-theme", "dark");
    }
    else
    {
        $("html, #cardContainer").attr("data-bs-theme", "light");
    }

    $(".theme").click(function (){
    themeToggle();
    });

    $(".favorite-form").submit(function(event){
        event.preventDefault();
         $.ajax({
            url:$(this).attr('action'),
             type: 'POST',
             data: {
                'event_name': $(this).find('[name="event_name"]').val(),
                'venue_name': $(this).find('[name="venue_name"]').val(),
                'event_date': $(this).find('[name="event_date"]').val(),
                'event_url': $(this).find('[name="event_url"]').val(),
                'csrfmiddlewaretoken':
                $(this).find('[name="csrfmiddlewaretoken"]').val()
        },
        dataType: 'json',

        success: function(data) {
            alert(data.message);
        }
    });
});
});

function themeToggle()
{
    let baseTheme = $("html").attr("data-bs-theme");
    if (baseTheme === "light")
    {
        $("html, #cardContainer").attr("data-bs-theme", "dark");
        localStorage.setItem("theme", "dark");
    }
    else
    {
        $("html, #cardContainer").attr("data-bs-theme", "light");
        localStorage.setItem("theme", "dark");
    }
}