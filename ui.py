from PIL import Image
import streamlit as st
import database as db


# Lost item registration form
def report_form():

    with st.form("report", clear_on_submit=True):

        st.subheader("Report a lost item")

        name = st.text_input(
            "Item and description",
            placeholder="Blue bottle with a star sticker"
        )

        location = st.text_input(
            "Where did you last see it?"
        )

        photo = st.file_uploader(
            "Optional photo",
            type=["jpg", "jpeg", "png"]
        )

        if st.form_submit_button("Post report"):

            if name.strip() and location.strip():

                if photo:
                    try:
                        Image.open(photo).verify()
                    except (OSError, ValueError, SyntaxError,
                            Image.DecompressionBombError):

                        st.warning("Choose a valid, smaller JPG or PNG.")
                        return

                db.add_item(
                    name.strip(),
                    location.strip(),
                    photo.getvalue() if photo else None
                )

                st.success("Report posted.")

            else:
                st.warning("Enter both the item and location.")


# Display reported items
def show_items():

    items = db.get_items()

    if not items:
        st.info("No reports yet.")

    for item_id, name, location, photo, pickup in items:

        with st.container(border=True):

            st.text(f"#{item_id}  {name}")

            st.text(f"Last seen at {location}")

            if photo:
                st.image(photo, width=180)

            if pickup:

                st.success("Found")

                st.text(f"Collect from {pickup}")

            else:

                st.warning("Lost")

                with st.form(f"found_{item_id}"):

                    place = st.text_input(
                        "Where did you hand it in?"
                    )

                    if st.form_submit_button("Mark as found"):

                        if place.strip():

                            db.mark_found(
                                item_id,
                                place.strip()
                            )

                            st.rerun()

                        else:
                            st.warning("Enter a pickup location.")