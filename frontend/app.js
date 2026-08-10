console.log("app.js loaded");
async function doLogin(){

  const un = $('#login-user').value.trim();
  const pw = $('#login-pass').value;

  const alert = $('#login-alert');

  const show = m => {
    alert.textContent = m;
    alert.classList.add('show');
  };


  if(!un || !pw)
    return show('Enter user ID and password.');


  try {

    await apiLogin(un, pw);


    SESSION = {
      last: Date.now()
    };


    alert.classList.remove('show');
    $('#login-pass').value = '';

    enterApp();


  } catch(error) {

    show('Sign-in failed. Check your credentials.');

  }

}

async function doLogin(){

  const un = $('#login-user').value.trim();
  const pw = $('#login-pass').value;

  const alert = $('#login-alert');

  const show = m => {
    alert.textContent = m;
    alert.classList.add('show');
  };

  if(!un || !pw)
    return show('Enter user ID and password.');

  try {

    const data = await apiLogin(un, pw);

    SESSION = {
      role: data.role,
      mustChange: data.mustChange,
      last: Date.now()
    };

    alert.classList.remove('show');
    $('#login-pass').value = '';

    enterApp();

  } catch(error) {

    show('Sign-in failed. Check your credentials.');

  }

}


(async function init(){

  paintLogos();

  // دي هنشيلها بعدين لأنها خاصة بالـ localStorage
  await seedIfEmpty();

  refreshSeedHint();

  $('#login-btn').onclick = doLogin;

  $('#login-pass').addEventListener('keydown', e=>{
    if(e.key === 'Enter')
      doLogin();
  });

  $('#login-user').addEventListener('keydown', e=>{
    if(e.key === 'Enter')
      $('#login-pass').focus();
  });

  $('#logout-btn').onclick = ()=>doLogout();

})();