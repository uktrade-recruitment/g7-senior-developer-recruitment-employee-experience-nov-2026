from wagtail import hooks
from wagtail.admin.menu import MenuItem


@hooks.register("register_admin_menu_item")
def register_profiles_menu_item():
    # Add Profiles to the Wagtail admin menu, using the Wagtail snippet editor
    return MenuItem("Profiles", "/django-admin/profiles/profile/", icon_name="user")
