from django import forms

from .models import Site


class SiteForm(forms.ModelForm):
    class Meta:
        model = Site
        fields = [
            'nom',
            'adresse',
            'client_nom',
            'nombre_techniciens_prevus',
            'latitude',
            'longitude',
            'superviseur',
            'actif'
        ]

        widgets = {
            'nom': forms.TextInput(attrs={'class': 'input input-bordered w-full'}),
            'client_nom': forms.TextInput(attrs={'class': 'input input-bordered w-full'}),

            'adresse': forms.Textarea(attrs={
                'class': 'textarea textarea-bordered w-full',
                'rows': 2
            }),

            'nombre_techniciens_prevus': forms.NumberInput(attrs={
                'class': 'input input-bordered w-full'
            }),

            'latitude': forms.NumberInput(attrs={
                'class': 'input input-bordered w-full',
                'step': 'any'
            }),

            'longitude': forms.NumberInput(attrs={
                'class': 'input input-bordered w-full',
                'step': 'any'
            }),

            'superviseur': forms.Select(attrs={
                'class': 'select select-bordered w-full'
            }),

            'actif': forms.CheckboxInput(attrs={
                'class': 'toggle toggle-primary'
            }),
        }


class SuperviseurSiteForm(forms.ModelForm):

    class Meta:
        model = Site
        fields = [
            'nom',
            'adresse',
            'client_nom',
            'nombre_techniciens_prevus',
            'latitude',
            'longitude',
            
        ]

        widgets = {
            'nom': forms.TextInput(attrs={'class': 'input input-bordered w-full'}),
            'client_nom': forms.TextInput(attrs={'class': 'input input-bordered w-full'}),

            'adresse': forms.Textarea(attrs={
                'class': 'textarea textarea-bordered w-full',
                'rows': 2
            }),

            'nombre_techniciens_prevus': forms.NumberInput(attrs={
                'class': 'input input-bordered w-full'
            }),

            'latitude': forms.NumberInput(attrs={
                'class': 'input input-bordered w-full',
                'step': 'any'
            }),

            'longitude': forms.NumberInput(attrs={
                'class': 'input input-bordered w-full',
                'step': 'any'
            }),

        }



class SiteParametresForm(forms.Form):
    """Réglages d'un site depuis le backoffice : superviseur, effectif prévu, activité."""

    superviseur_id = forms.ModelChoiceField(queryset=None, required=False)
    nb_prevus = forms.IntegerField(min_value=0)
    actif = forms.BooleanField(required=False)

    def __init__(self, *args, **kwargs):
        from users.models import User

        super().__init__(*args, **kwargs)
        self.fields["superviseur_id"].queryset = User.objects.filter(role="superviseur", is_active=True)
