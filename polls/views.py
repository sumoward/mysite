
from django.db.models import F
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.views import generic
from django.views.decorators.http import require_POST

from polls.models import Poll


def published_polls():
    return Poll.objects.filter(pub_date__lte=timezone.now())


class IndexView(generic.ListView):
    template_name = 'polls/index.html'
    context_object_name = 'latest_poll_list'

    def get_queryset(self):
        """
        Return the last five published polls (not including those set to be
        published in the future).
        """
        return published_polls().order_by('-pub_date')[:5]


class DetailView(generic.DetailView):
    template_name = 'polls/detail.html'

    def get_queryset(self):
        """
        Excludes any polls that aren't published yet.
        """
        return published_polls()


class ResultsView(DetailView):
    template_name = 'polls/results.html'


@require_POST
def vote(request, poll_id):
    poll = get_object_or_404(published_polls(), pk=poll_id)
    try:
        updated = poll.choice_set.filter(pk=request.POST.get('choice')).update(
            votes=F('votes') + 1
        )
    except ValueError:
        updated = 0

    if not updated:
        return render(request, 'polls/detail.html', {
            'poll': poll,
            'error_message': "You didn't select a choice.",
        })

    return redirect('polls:results', pk=poll.pk)