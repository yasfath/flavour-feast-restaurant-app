from sqlalchemy.orm import Session
import models
import schemas

def get_user_by_email(db: Session, email: str):
    return db.query(models.User).filter(models.User.email == email).first()

def get_user_by_phone(db: Session, phone: str):
    return db.query(models.User).filter(models.User.phone == phone).first()

def create_user(db: Session, user: schemas.UserCreate):
    db_user = models.User(
        name=user.name,
        email=user.email,
        phone=user.phone
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

def create_order(db: Session, order: schemas.OrderCreate):
    db_order = models.Order(
        customer_name=order.name,
        phone=order.phone,
        address=order.address,
        payment_method=order.payment,
        order_type=order.orderType,
        special_instructions=order.specialInstructions,
        coupon_code=order.couponCode,
        subtotal=order.subtotal,
        discount=order.discount,
        cgst=order.cgst,
        sgst=order.sgst,
        delivery=order.delivery,
        grand_total=order.grandTotal
    )

    db.add(db_order)
    db.commit()
    db.refresh(db_order)

    for item in order.items:
        db_item = models.OrderItem(
            order_id=db_order.id,
            item_id=item.id,
            name=item.name,
            price=item.price,
            quantity=item.quantity
        )
        db.add(db_item)

    db.commit()
    return db_order

def create_booking(db: Session, booking: schemas.BookingCreate):
    db_booking = models.Booking(
        name=booking.name,
        phone=booking.phone,
        booking_date=booking.booking_date,
        booking_time=booking.booking_time,
        guests=booking.guests
    )
    db.add(db_booking)
    db.commit()
    db.refresh(db_booking)
    return db_booking

def create_feedback(db: Session, feedback: schemas.FeedbackCreate):
    db_feedback = models.Feedback(
        rating=feedback.rating,
        feedback_type=feedback.feedbackType,
        message=feedback.message,
        name=feedback.name or "Guest",
        phone=feedback.phone or "",
        created_at=feedback.createdAt or ""
    )
    db.add(db_feedback)
    db.commit()
    db.refresh(db_feedback)
    return db_feedback

def get_feedbacks(db: Session):
    return db.query(models.Feedback).order_by(models.Feedback.id.desc()).all()

def create_admin_record(db: Session, record_type: str, record: schemas.AdminRecordCreate):
    values = (record.values + ["", "", ""])[:3]
    db_record = models.AdminRecord(
        record_type=record_type,
        field_one=values[0],
        field_two=values[1],
        field_three=values[2]
    )
    db.add(db_record)
    db.commit()
    db.refresh(db_record)
    return db_record

def get_admin_records(db: Session, record_type: str):
    return (
        db.query(models.AdminRecord)
        .filter(models.AdminRecord.record_type == record_type)
        .order_by(models.AdminRecord.id.desc())
        .all()
    )

def delete_admin_record(db: Session, record_type: str, record_id: int):
    record = (
        db.query(models.AdminRecord)
        .filter(models.AdminRecord.record_type == record_type, models.AdminRecord.id == record_id)
        .first()
    )
    if not record:
        return False
    db.delete(record)
    db.commit()
    return True

def get_orders(db: Session):
    return db.query(models.Order).order_by(models.Order.id.desc()).all()

def get_order(db: Session, order_id: int):
    return db.query(models.Order).filter(models.Order.id == order_id).first()

def get_bookings(db: Session):
    return db.query(models.Booking).order_by(models.Booking.id.desc()).all()
