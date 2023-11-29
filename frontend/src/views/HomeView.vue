<template>
  <main class="home">
    <h2 style="font-size: 36px; font-family: Arial, sans-serif;">Hello Students!</h2>
    <p style="font-size: 18px; margin-bottom: 2rem;"><br><br>Welcome to the new student admin. Here you will be able to register for classes,
      view them in your schedule, as well as update your profile will all of your relevant information.
    </p>
    <gray-box>
      <div class="gray-box-content">
        Technology Support: &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;
        © 2023 University of Connecticut<br>
        Luke.pepin@uconn.edu<br>
        Kevin.sarango@uconn.edu<br>
        Richard.vega@uconn.edu <br>
        <img src="../assets/UConn_Words.png" alt="UConn Words">
      </div>
    </gray-box>   
  </main>
</template>

<script setup>
import { useRouter } from 'vue-router';

const router = useRouter();

function handleSubmit() {
  router.push('/Husky37');
}
</script>

<style scoped>

.home {
  height: 100vh; /* Cover the full viewport height */
  background-image: url('../assets/UConnHome.png');
  background-size: 100% 70%;
  background-position: center top;
  background-repeat: no-repeat;
  clip-path: polygon(0 0, 100% 0, 100% 100%, 0% 100%);
}

.home {
  padding: 1rem;
  text-align: center;
}

.home h2 {
  font-size: 26px;
  font-weight: bold;
  margin-bottom: 30rem;
  color: #090334;
}

.home p {
  font-size: 24px;
  color: #090334;
}

.home gray-box {
  position: absolute;
  bottom: 20;
  left: 0;
  width: 100%;
  height: 220px; 
  background-color: #000E2F; 
}
.gray-box-content {
  color: rgb(255, 255, 255); 
  font-size: 15px; 
  font-weight: bold;
  text-align: left;
  margin-left: 85px;
  line-height: 25px; 
}
.gray-box-content img {
  max-width: 150px; /* Set the maximum width for the image */
  max-height: 150px; /* Set the maximum height for the image */
  margin-left: 545px; /* Center the image horizontally */
  display: inline-block; /* Remove any inline spacing */
}

</style>