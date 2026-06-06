$(document).ready(function () {
    // Init
    $('.image-section').hide();
    $('.loader').hide();
    $('#result').hide();

    function readURL(input) {
        if (input.files && input.files[0]) { //checks if the user has selected an image file

            //FileReader object is used to read the contents of the selected image file
            var reader = new FileReader();
            reader.onload = function (e) { //The onload event handler function is set up to be called when the FileReader object has finished reading the image file. This function sets the src attribute of the image element with the id="imagePreview" to the data URL of the selected image file.
                $('#imagePreview').attr( 'src', e.target.result );
            }

            //This method reads the image file and returns a data URL that can be used as the src attribute of an image element
            reader.readAsDataURL(input.files[0]);
        }
    }

    //user selects an image file using the input element, 
    //the following actions will be taken
    $("#imageUpload").change(function () {
        $('.image-section').show();
        $('#btn-predict').show();
        $('#result').text(''); //to clear text
        $('#result').hide();
        readURL(this);
    });


    // Predict
    

});
