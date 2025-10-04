document.addEventListener("DOMContentLoaded", function() {
    // ---------- Login/Signup toggle ----------
    const loginForm = document.getElementById('login-form');
    const signupForm = document.getElementById('signup-form');

    if (loginForm && signupForm) {
        document.getElementById('toggle-signup')?.addEventListener('click', e => {
            e.preventDefault();
            loginForm.style.display = 'none';
            signupForm.style.display = 'flex';
        });

        document.getElementById('toggle-login')?.addEventListener('click', e => {
            e.preventDefault();
            loginForm.style.display = 'flex';
            signupForm.style.display = 'none';
        });
    }

    // ---------- Booking Popup ----------
    const bookBtn = document.getElementById('book-now-btn');
    const popup = document.getElementById('booking-popup');
    const closePopup = document.getElementById('close-popup');
    const calendar = document.getElementById('calendar');
    const currentMonthYear = document.getElementById('currentMonthYear');
    const prevMonthBtn = document.getElementById('prevMonthBtn');
    const nextMonthBtn = document.getElementById('nextMonthBtn');

    if (!bookBtn || !popup || !closePopup || !calendar) return;

    // Global variables
    let today = new Date();
    let currentMonth = today.getMonth();
    let currentYear = today.getFullYear();
    let startDate = null;
    let endDate = null;
    let selectingStart = true;

    // Sample booked dates (from DB later)
    const bookedDates = [
        { start: "2025-01-10", end: "2025-01-12" },
        { start: "2025-02-05", end: "2025-02-07" },
    ];

    // Open popup or redirect if not logged in
    bookBtn.addEventListener('click', e => {
        e.preventDefault();
        if (!window.userIsAuthenticated) {
            window.location.href = "/login/";
            return;
        }
        popup.style.display = 'flex';
        updateCalendar();
    });

    closePopup.addEventListener('click', () => popup.style.display = 'none');
    window.addEventListener('click', e => { if (e.target === popup) popup.style.display = 'none'; });

    prevMonthBtn.addEventListener('click', () => {
        currentMonth--;
        if (currentMonth < 0) { currentMonth = 11; currentYear--; }
        updateCalendar();
    });

    nextMonthBtn.addEventListener('click', () => {
        currentMonth++;
        if (currentMonth > 11) { currentMonth = 0; currentYear++; }
        updateCalendar();
    });

    function updateCalendar() {
        calendar.innerHTML = '';
        const firstDay = new Date(currentYear, currentMonth, 1);
        const lastDay = new Date(currentYear, currentMonth + 1, 0);
        currentMonthYear.textContent = `${firstDay.toLocaleString('default', { month: 'long' })} ${currentYear}`;

        for (let day = 1; day <= lastDay.getDate(); day++) {
            const dayDate = new Date(currentYear, currentMonth, day);
            const dayDiv = document.createElement('div');
            dayDiv.className = 'day';
            dayDiv.textContent = day;
            dayDiv.dataset.date = dayDate.toISOString().split('T')[0];

            // Disable past dates
            if (dayDate < today) dayDiv.classList.add('disabled');

            // Highlight booked dates with half-day logic
            bookedDates.forEach(b => {
                const start = new Date(b.start);
                const end = new Date(b.end);
                if (dayDate.toISOString().split('T')[0] === b.start) dayDiv.classList.add('afternoon');
                else if (dayDate.toISOString().split('T')[0] === b.end) dayDiv.classList.add('morning');
                else if (dayDate > start && dayDate < end) dayDiv.classList.add('full');
            });

            // Click to select
            dayDiv.addEventListener('click', () => {
                if (dayDiv.classList.contains('disabled') || dayDiv.classList.contains('full')) return;

                if (selectingStart) {
                    startDate = dayDate;
                    endDate = null;
                    selectingStart = false;
                } else {
                    if (dayDate <= startDate) { alert("End date must be after start date"); return; }
                    endDate = dayDate;
                    selectingStart = true;
                }
                highlightSelection();
            });

            calendar.appendChild(dayDiv);
        }
    }

    function highlightSelection() {
        document.querySelectorAll('.day').forEach(day => day.classList.remove('selected'));
        if (!startDate) return;
        document.querySelectorAll('.day').forEach(day => {
            const dayD = new Date(day.dataset.date);
            if (dayD >= startDate && (!endDate || dayD <= endDate)) {
                day.classList.add('selected');
            }
        });
    }
});

