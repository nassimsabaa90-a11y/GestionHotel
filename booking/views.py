from django.shortcuts import render, get_object_or_404
from .models import Room, Booking
from django.http import HttpResponse
from django.template.loader import render_to_string
from weasyprint import HTML

# Affiche la page avec les DEUX tableaux
def room_list(request):
    rooms = Room.objects.all()
    # TRÈS IMPORTANT : On récupère les réservations ici
    bookings = Booking.objects.all() 
    return render(request, 'booking/room_list.html', {
        'rooms': rooms, 
        'bookings': bookings
    })

# Génère le fichier PDF (WeasyPrint)
def generate_pdf(request, booking_id):
    booking = get_object_or_404(Booking, id=booking_id)
    html_string = render_to_string('booking/pdf_template.html', {'booking': booking})
    html = HTML(string=html_string)
    pdf = html.write_pdf()
    
    response = HttpResponse(pdf, content_type='application/pdf')
    response['Content-Disposition'] = f'inline; filename="facture_{booking.id}.pdf"'
    return response