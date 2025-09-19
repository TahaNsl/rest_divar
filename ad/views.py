from rest_framework.generics import ListAPIView, DestroyAPIView, CreateAPIView
from ad.models import Ad
from ad.serializers import AdSerializer


class AdList(ListAPIView):
    queryset = Ad.objects.all()
    serializer_class = AdSerializer


class AdsByCity(ListAPIView):
    serializer_class = AdSerializer

    def get_queryset(self):
        city = self.kwargs["city"]
        return Ad.objects.filter(city=city)


class AdsByCategory(ListAPIView):
    serializer_class = AdSerializer

    def get_queryset(self):
        category_name = self.kwargs["category_name"]
        return Ad.objects.filter(category__name=category_name)


class AdDeleteView(DestroyAPIView):
    queryset = Ad.objects.all()
    serializer_class = AdSerializer


class AdCreateView(CreateAPIView):
    queryset = Ad.objects.all()
    serializer_class = AdSerializer