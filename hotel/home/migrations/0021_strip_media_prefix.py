# Strips the legacy "media/" prefix from stored image names.
#
# These rows were written while upload_to='media' and MEDIA_ROOT was unset, so the
# prefix ended up inside the database column. With MEDIA_ROOT now pointing at
# <BASE_DIR>/media, that prefix is applied a second time and .url resolves to
# /media/media/<file> instead of /media/<file>.
from django.db import migrations

PREFIX = "media/"

# (app_label, model_name, field_name)
IMAGE_FIELDS = [
    ("home", "Location", "pic"),
    ("home", "Amminities", "icon"),
    ("home", "Hotel", "image"),
    ("home", "Menu", "pic"),
    ("cafe", "Cafe", "cafe_image"),
    ("blog", "Blog", "image"),
    ("blog", "Blog", "author_pic"),
    ("user", "Profile", "image"),
]


def strip_prefix(apps, schema_editor):
    for app_label, model_name, field_name in IMAGE_FIELDS:
        model = apps.get_model(app_label, model_name)
        qs = model.objects.filter(**{f"{field_name}__startswith": PREFIX})
        for obj in qs.iterator():
            name = getattr(obj, field_name).name
            setattr(obj, field_name, name[len(PREFIX):])
            obj.save(update_fields=[field_name])


def add_prefix(apps, schema_editor):
    for app_label, model_name, field_name in IMAGE_FIELDS:
        model = apps.get_model(app_label, model_name)
        qs = model.objects.exclude(**{field_name: ""}).exclude(**{field_name: None})
        for obj in qs.iterator():
            name = getattr(obj, field_name).name
            if not name.startswith(PREFIX):
                setattr(obj, field_name, PREFIX + name)
                obj.save(update_fields=[field_name])


class Migration(migrations.Migration):

    dependencies = [
        ("home", "0020_alter_amminities_icon_alter_hotel_image_and_more"),
        ("cafe", "0002_alter_cafe_cafe_image"),
        ("blog", "0007_alter_blog_author_pic_alter_blog_image"),
        ("user", "0002_alter_profile_image"),
    ]

    operations = [
        migrations.RunPython(strip_prefix, add_prefix),
    ]
