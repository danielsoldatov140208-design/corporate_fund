from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [
        ("portal", "0011_alter_project_image"),
        ("portal", "0011_import_site_projects"),
    ]

    operations = [
        migrations.AlterField(
            model_name="event",
            name="image",
            field=models.ImageField(blank=True, upload_to="events/"),
        ),
        migrations.AlterField(
            model_name="news",
            name="image",
            field=models.ImageField(blank=True, upload_to="news/"),
        ),
        migrations.AlterField(
            model_name="partner",
            name="logo",
            field=models.ImageField(blank=True, upload_to="partners/"),
        ),
        migrations.AlterField(
            model_name="trustee",
            name="image",
            field=models.ImageField(blank=True, upload_to="photos_trustees/"),
        ),
    ]
