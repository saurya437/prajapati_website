function setPresetAmount(value) {
  const amountInput = document.getElementById("amount");
  if (amountInput) {
    amountInput.value = value;
    amountInput.focus();
  }
}

function payNow() {
  const name = document.getElementById("donor_name")?.value.trim();
  const email = document.getElementById("donor_email")?.value.trim();
  const amount = Number(document.getElementById("amount")?.value || 0);

  if (!name) {
    alert("Please enter your name.");
    return;
  }

  if (!email) {
    alert("Please enter your email.");
    return;
  }

  if (!amount || amount <= 0) {
    alert("Please enter a valid donation amount.");
    return;
  }

  const options = {
    key: "YOUR_RAZORPAY_KEY",
    amount: amount * 100,
    currency: "INR",
    name: "Prajapati Foundation",
    description: "Donation",
    theme: {
      color: "#235347"
    },
    handler: async function (response) {
      try {
        const saveResponse = await fetch("/donation/save/", {
          method: "POST",
          headers: {
            "Content-Type": "application/json"
          },
          body: JSON.stringify({
            name: name,
            email: email,
            amount: amount,
            payment_id: response.razorpay_payment_id
          })
        });

        if (saveResponse.ok) {
          window.location.reload();
        } else {
          alert("Payment completed, but saving the donor record failed.");
        }
      } catch (error) {
        alert("Payment completed, but something went wrong while saving the record.");
      }
    }
  };

  const rzp = new Razorpay(options);
  rzp.open();
}