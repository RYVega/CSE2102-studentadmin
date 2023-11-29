<template>
  <div class="Profile">
    <h2>User Profile</h2>
    <!-- Add your schedule content here -->
    <table>
      <thead>
        <tr>
          <th>Name</th>
          <th>Email Address</th>
          <th>NetID</th>
          <th>Student ID</th>
          <th>Password</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <td>John Doe</td>
          <td>johndoe@example.com</td>
          <td>johndoe123</td>
          <td>123456789</td>
          <td>********</td>
        </tr>
      </tbody>
    </table>
  </div>
</template>

<script>
export default {
  name: 'Profile',
};
</script>

<style scoped>
.Profile {
  padding: 1rem;
  text-align: center;
}

.Profile h2 {
  font-size: 40px;
  margin-bottom: 1rem;
  color: #000E2F;
}

table {
  width: 100%;
  border-collapse: collapse;
  margin-top: 1rem;
}

th, td {
  padding: 0.5rem;
  border: 1px solid #000;
}

th {
  background-color: #000E2F;
  color: #FFF;
}
</style>