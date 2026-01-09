from .models import (UserProfile,City,Follow,Post,PostLike,HashTag,
                     PostContent,Review,ReviewLike)
from rest_framework import serializers
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate



class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['username', 'email', 'password', 'first_name', 'last_name', 'age',
                  'phone_number']
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        user = UserProfile.objects.create_user(**validated_data)
        return user


class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        user = authenticate(**data)
        if user and user.is_active:
            return user
        raise serializers.ValidationError("Неверные учетные данные")

    def to_representation(self, instance):
        refresh = RefreshToken.for_user(instance)
        return {
            'user': {
                'username': instance.username,
                'email': instance.email,
            },
            'access': str(refresh.access_token),
            'refresh': str(refresh),
        }


class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['id','username','user_photo','is_official','date_registered','phone_number']


class UserProfilePostSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['username']


class CitySerializer(serializers.ModelSerializer):
    class Meta:
        model = City
        fields = ['id','city_name']


class HashtagSerializer(serializers.ModelSerializer):
    class Meta:
        model = HashTag
        fields = ['hashtag_name']


class FollowSerializer(serializers.ModelSerializer):
    class Meta:
        model = Follow
        fields = ['follower','following']


class PostContentSerializer(serializers.ModelSerializer):
    class Meta:
        model = PostContent
        fields = ['content']


class PostLikeSerializer(serializers.ModelSerializer):
    user = UserProfileSerializer()
    class Meta:
        model = PostLike
        fields = ['like','user']


class ReviewLikeSerializer(serializers.ModelSerializer):
    class Meta:
        model = ReviewLike
        fields = '__all__'


class ReviewSerializer(serializers.ModelSerializer):
    review_like = ReviewLikeSerializer(many=True, read_only=True)
    user = UserProfilePostSerializer()
    created_date = serializers.DateTimeField(format= '%Y-%m-%d %H:%M')
    class Meta:
        model = Review
        fields = ['id','user','parent','comment','created_date','review_like']


class PostListSerializer(serializers.ModelSerializer):
    post_content = PostContentSerializer()
    post_like = PostLikeSerializer(many=True,read_only=True)
    review_post = ReviewSerializer(many=True,read_only=True)
    user = UserProfilePostSerializer()
    created_date = serializers.DateField(format='%d-%m-%Y')
    class Meta:
        model = Post
        fields = ['user','created_date','hashtag','post_content','post_like','review_post']



class PostDetailSerializer(serializers.ModelSerializer):
    post_content = PostContentSerializer()
    post_like = PostLikeSerializer(many=True,read_only=True)
    review_post = ReviewSerializer(many=True,read_only=True)
    user = UserProfilePostSerializer()
    city = CitySerializer()
    hashtag = HashtagSerializer(many=True,read_only=True)
    class Meta:
        model = Post
        fields = ['user','created_date','hashtag','post_content','post_like','review_post',
                  'city']