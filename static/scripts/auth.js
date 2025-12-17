// ---------------------------
// Config
// ---------------------------

const clientId = '600823554436-khlrtf1464dd3ac3dssf8gb24f3drj96.apps.googleusercontent.com';  // Google OAuth Client ID
const redirectUri = 'http://localhost:5500'; // your frontend URL
const backendUrl = 'http://localhost:8000/auth/oauth-login'; // your FastAPI backend

const loginBtn = document.getElementById('google-login');
const logoutBtn = document.getElementById('logout');
const loginContainer = document.getElementById('login-container');
const profileContainer = document.getElementById('profile-container');
const profileName = document.getElementById('profile-name');
const profilePic = document.getElementById('profile-pic');

// ---------------------------
// Step 1: Redirect user to Google OAuth
// ---------------------------
loginBtn.addEventListener('click', () => {
  const oauth2Endpoint = 'https://accounts.google.com/o/oauth2/v2/auth';
  const params = {
    client_id: clientId,
    redirect_uri: redirectUri,
    response_type: 'token',
    scope: 'https://www.googleapis.com/auth/userinfo.profile https://www.googleapis.com/auth/userinfo.email',
  };
  const url = `${oauth2Endpoint}?${new URLSearchParams(params).toString()}`;
  window.location = url;
});

// ---------------------------
// Step 2: Handle Google OAuth callback
// ---------------------------
async function handleOAuthLogin() {
  const hash = window.location.hash.substring(1);
  const params = new URLSearchParams(hash);
  const accessToken = params.get('access_token');

  if (!accessToken) return;

  try {
    // Send Google access token to backend
    const res = await fetch(backendUrl, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ provider: 'google', access_token: accessToken })
    });

    if (!res.ok) throw new Error('Backend login failed');
    const data = await res.json();
    const jwt = data.access_token;

    // Optional: fetch profile info directly from Google API
    const profileRes = await fetch('https://www.googleapis.com/oauth2/v2/userinfo', {
      headers: { Authorization: `Bearer ${accessToken}` }
    });
    const profile = await profileRes.json();

    profileName.textContent = profile.name;
    profilePic.src = profile.picture;

    loginContainer.style.display = 'none';
    profileContainer.style.display = 'block';

    // Remove access token from URL
    window.history.replaceState({}, document.title, "/");

    // Store JWT for API requests
    localStorage.setItem('jwt', jwt);

  } catch (err) {
    console.error(err);
    alert('Login failed');
  }
}

// ---------------------------
// Step 3: Logout
// ---------------------------
logoutBtn.addEventListener('click', () => {
  localStorage.removeItem('jwt');
  profileContainer.style.display = 'none';
  loginContainer.style.display = 'block';
});

// ---------------------------
// On page load
// ---------------------------
window.onload = handleOAuthLogin;
