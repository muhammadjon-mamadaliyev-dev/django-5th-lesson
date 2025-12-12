from rest_framework import serializers
from .models import Test, Savol, Javob, TanlanganJavob, YuborilganTest


class JavobSerializer(serializers.ModelSerializer):
    class Meta:
        model = Javob
        fields = ("id", "matn", "togri")


class SavolSerializer(serializers.ModelSerializer):
    variantlar = JavobSerializer(many=True)

    class Meta:
        model = Savol
        fields = ("id", "matn", "variantlar")

    def validate_variantlar(self, qiymat):
        """
        Faqat bitta to‘g‘ri javob bo'lishi shart
        """
        if sum(1 for v in qiymat if v.get("togri")) != 1:
            raise serializers.ValidationError("Savolda aniq bitta to‘g‘ri javob bo'lishi shart!")
        return qiymat

    def create(self, tasdiqlangan):
        variantlar = tasdiqlangan.pop("variantlar")
        savol = Savol.objects.create(**tasdiqlangan)

        for v in variantlar:
            Javob.objects.create(savol=savol, **v)

        return savol


class TestSerializer(serializers.ModelSerializer):
    savollar = SavolSerializer(many=True, read_only=True)

    class Meta:
        model = Test
        fields = ("id", "nomi", "yaratuvchi", "savollar")
        read_only_fields = ("yaratuvchi",)


class TanlovSerializer(serializers.Serializer):
    savol = serializers.PrimaryKeyRelatedField(queryset=Savol.objects.all())
    javob = serializers.PrimaryKeyRelatedField(queryset=Javob.objects.all())


class YuborilganTestSerializer(serializers.ModelSerializer):
    tanlanganlar = TanlovSerializer(many=True)

    class Meta:
        model = YuborilganTest
        fields = ("id", "foydalanuvchi", "togri_soni", "yuborilgan_vaqt", "tanlanganlar")
        read_only_fields = ("foydalanuvchi", "togri_soni", "yuborilgan_vaqt", "test")

    def create(self, tasdiqlangan):
        tanlovlar = tasdiqlangan.pop("tanlanganlar")
        test = tasdiqlangan.pop("test")
        user = self.context["request"].user

        natija = YuborilganTest.objects.create(test=test, foydalanuvchi=user)

        togri_son = 0

        for tanlov in tanlovlar:
            javob = tanlov["javob"]
            togri = javob.togri

            TanlanganJavob.objects.create(
                natija=natija,
                savol=tanlov["savol"],
                javob=javob,
                togri=togri
            )

            if togri:
                togri_son += 1

        natija.togri_soni = togri_son
        natija.save()

        return natija