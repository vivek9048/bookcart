

function showAlert(event){

 event.preventDefault();








var username=document.getElementById('username').value;
var first_name=document.getElementById('first_name').value;
var email=document.getElementById('email').value;
var password=document.getElementById('password').value;
var password1=document.getElementById('password1').value;

if(!username || !first_name || !last_name || !email || !password || !password1){

alert('please fill out the required field')

}

else{


alert("registration successfull now you can login");
}

}