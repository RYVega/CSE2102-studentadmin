<template>
  <div class="schedule">
    <h2>Schedule</h2>
    <div class="table-container">
      <table>
        <thead>
          <tr>
            <th></th>
            <th v-for="day in days" :key="day">{{ day }}</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="time in times" :key="time">
            <td>{{ time }}</td>
            <td v-for="(day, index) in days" :key="day" :class="{ 'sunday-fix': index === 6 }">
              <span>{{ schedule[day][time] }}</span>
            </td>
          </tr>
        </tbody>
      </table>
    </div>
  </div>
</template>

<script>
export default {
  name: 'ScheduleView',
  data() {
    return {
      days: ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday'],
      times: ['8:00am', '9:00am', '10:00am', '11:00am', '12:00pm', '1:00pm', '2:00pm', '3:00pm', '4:00pm', '5:00pm', '6:00pm'],
      schedule: {
        Monday: {},
        Tuesday: {},
        Wednesday: {},
        Thursday: {},
        Friday: {},
        Saturday: {},
        Sunday: {},
      },
    };
  },
};
</script>

<style scoped>
.schedule {
  padding: 1rem;
  text-align: center;
  overflow-x: auto;
}

.schedule h2 {
  font-size: 40px;
  margin-bottom: 1rem;
  color: #000E2F;
}

/* Styling for table cells */
.schedule .table-container {
  max-width: 100%;
}

.schedule table {
  border-collapse: collapse;
  width: 100%;
  table-layout: fixed;
}

.schedule table td, .schedule table th {
  border: 1px solid #000;
  padding: 8px;
  width: calc(100% / 8);
}

.sunday-fix {
  width: calc(100% / 8);
}
</style>