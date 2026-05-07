from flask import Blueprint, render_template, redirect, url_for, request
from flask_login import login_required, current_user
from extensions import db
from models import Zeiteintrag
from datetime import datetime

tracking = Blueprint('tracking', __name__)

@tracking.route('/start', methods=['POST'])
@login_required
def start():
    # Prüfen ob schon ein aktiver Eintrag läuft
    aktiver_eintrag = Zeiteintrag.query.filter_by(
        user_id=current_user.id,
        end_zeit=None
    ).first()

    if not aktiver_eintrag:
        eintrag = Zeiteintrag(
            user_id=current_user.id,
            start_zeit=datetime.now(),
            taetigkeit=request.form.get('taetigkeit', '')
        )
        db.session.add(eintrag)
        db.session.commit()

    return redirect(url_for('index'))

@tracking.route('/stop', methods=['POST'])
@login_required
def stop():
    aktiver_eintrag = Zeiteintrag.query.filter_by(
        user_id=current_user.id,
        end_zeit=None
    ).first()

    if aktiver_eintrag:
        aktiver_eintrag.end_zeit = datetime.now()
        db.session.commit()

    return redirect(url_for('index'))

@tracking.route('/bearbeiten/<int:eintrag_id>', methods=['GET', 'POST'])
@login_required
def bearbeiten(eintrag_id):
    eintrag = Zeiteintrag.query.get(eintrag_id)

    # Sicherheit: nur eigene Einträge bearbeiten
    if not eintrag or eintrag.user_id != current_user.id:
        return redirect(url_for('index'))

    if request.method == 'POST':
        eintrag.taetigkeit = request.form.get('taetigkeit')
        db.session.commit()
        return redirect(url_for('index'))

    return render_template('bearbeiten.html', eintrag=eintrag)


@tracking.route('/loeschen/<int:eintrag_id>')
@login_required
def loeschen(eintrag_id):
    eintrag = Zeiteintrag.query.get(eintrag_id)

    # Sicherheit: nur eigene Einträge löschen
    if eintrag and eintrag.user_id == current_user.id:
        db.session.delete(eintrag)
        db.session.commit()

    return redirect(url_for('index'))