<template>
  <div class="Profile">
    <h2>User Profile</h2>
    <!-- Add your schedule content here -->
    <div class="table-container">
      <table>
        <tbody>
          <tr>
            <th>Name</th>
            <td>John Doe</td>
          </tr>
          <tr>
            <th>Permissions</th>
            <td>Student</td>
          </tr>
          <tr>
            <th>Email Address</th>
            <td>johndoe@example.com</td>
          </tr>
          <tr>
            <th>NetID</th>
            <td>johndoe123</td>
          </tr>
          <tr>
            <th>PeopleSoftID</th>
            <td>123456789</td>
          </tr>
          <tr>
            <th>Password</th>
            <td>********</td>
          </tr>
        </tbody>
      </table>
    </div>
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
.table-container {
  display: flex;
  flex-direction: column;
  align-items: center;
  margin-top: 1rem;
}
table {
  width: 100%;
  border-collapse: collapse;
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