from django.shortcuts import render, get_object_or_404, redirect
from .models import ValentineMessage

# First interface: send message
def send_message(request):
    if request.method == "POST":
        receiver = request.POST.get("receiver")
        sender = request.POST.get("sender")
        content = request.POST.get("content")

        # Save the message
        message = ValentineMessage.objects.create(
            sender_name=sender,
            receiver_name=receiver,
            content=content
        )

        # Build a link for the receiver to view the message
        receiver_link = request.build_absolute_uri(f"/card/{message.id}/")

        # Optionally: show confirmation to sender that message is created
        return render(request, "card/send_confirmation.html", {"receiver_link": receiver_link})

    # GET request → show first interface
    return render(request, "card/send.html")


# Second interface: receiver views message and can reply
def view_message(request, message_id):
    message = get_object_or_404(ValentineMessage, id=message_id)

    if request.method == "POST":
        # Save receiver's reply
        reply_content = request.POST.get("content")
        message.reply_content = reply_content
        message.save()

        # Show confirmation page to receiver to share link back with sender
        sender_link = request.build_absolute_uri(f"/card/{message.id}/")
        return render(request, "card/reply_confirmation.html", {"sender_link": sender_link})

    # GET request → show second interface (view message)
    return render(request, "card/view.html", {"message": message})
