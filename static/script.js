// Reveal-on-scroll for elements with .reveal
document.addEventListener('DOMContentLoaded', () => {
  const revealEls = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window) {
    const io = new IntersectionObserver((entries) => {
      entries.forEach(e => {
        if (e.isIntersecting) {
          e.target.classList.add('in-view');
          io.unobserve(e.target);
        }
      });
    }, { threshold: 0.15 });
    revealEls.forEach(el => io.observe(el));
  } else {
    revealEls.forEach(el => el.classList.add('in-view'));
  }

  // Contact form
  const form = document.querySelector('.contact-form');
  if (form) {
    const status = form.querySelector('.form-status');
    form.addEventListener('submit', async (e) => {
      e.preventDefault();
      status.textContent = 'Yuborilmoqda...';
      status.className = 'form-status';

      const data = {
        name: form.name.value.trim(),
        phone: form.phone.value.trim(),
        email: form.email.value.trim(),
        message: form.message.value.trim(),
      };

      if (!data.name || !data.phone || !data.message) {
        status.textContent = 'Iltimos, ism, telefon va xabar maydonlarini toʻldiring.';
        status.className = 'form-status err';
        return;
      }

      try {
        const res = await fetch('/api/contact', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify(data),
        });
        const result = await res.json();
        if (res.ok) {
          status.textContent = 'Rahmat! Soʻrovingiz qabul qilindi, tez orada aloqaga chiqamiz.';
          status.className = 'form-status ok';
          form.reset();
        } else {
          status.textContent = result.error || 'Xatolik yuz berdi. Qaytadan urinib koʻring.';
          status.className = 'form-status err';
        }
      } catch (err) {
        status.textContent = 'Serverga ulanib boʻlmadi. Qaytadan urinib koʻring.';
        status.className = 'form-status err';
      }
    });
  }
});