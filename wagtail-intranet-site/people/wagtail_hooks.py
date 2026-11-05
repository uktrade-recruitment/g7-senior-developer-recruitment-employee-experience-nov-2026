from wagtail import hooks
from wagtail.admin.menu import MenuItem


@hooks.register("register_admin_menu_item")
def register_people_menu_item():
    # Add People to the Wagtail admin menu, using the Wagtail snippet editor
    return MenuItem("People", "/django-admin/people/person/", icon_name="user")
