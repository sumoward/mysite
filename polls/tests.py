import datetime

from django.test import Client, TestCase
from django.utils import timezone
from django.urls import reverse
from django.utils.html import escape
from polls.models import Choice, Poll


class PollMethodTests(TestCase):

    def test_was_published_recently_with_future_poll(self):
        """
        was_published_recently() should return False from polls whose 
        pub_date is in the future
        """
        future_poll = Poll(pub_date=timezone.now() + datetime.timedelta(days=30))
        self.assertEqual(future_poll.was_published_recently(), False)


    def test_was_published_recently_with_old_poll(self):
        """
        was_published_recently() should return False for polls whose pub_date 
        is older than 1 day
        """
        old_poll = Poll(pub_date=timezone.now() - datetime.timedelta(days=30))
        self.assertEqual(old_poll.was_published_recently(), False)

    def test_was_published_recently_with_recent_poll(self):
        """
        was_published_recently() should return True for polls whose pub_date 
        is within the last day
        """
        recent_poll = Poll(pub_date=timezone.now() - datetime.timedelta(hours=1))
        self.assertEqual(recent_poll.was_published_recently(), True)


def create_poll(question, days):
    """
    Create a poll with the given 'question' published the given number of 
    'days' offset to now (negative for polls published in the past, 
    positive for polls that have yet to be published).
    """
    return Poll.objects.create(question=question,
            pub_date=timezone.now() + datetime.timedelta(days=days))


class PollViewTests(TestCase):
    
    def test_index_view_with_no_polls(self):
        """
        If no polls exist, an appropriate message should be displayed.
        """
        response = self.client.get(reverse('polls:index'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "No polls are available.")
        self.assertQuerySetEqual(response.context['latest_poll_list'], [])

    def test_index_view_with_a_past_poll(self):
        """
        Polls with a pub_date in the past should be displayed on the index page.
        """
        poll = create_poll(question="Past poll.", days=-30)
        response = self.client.get(reverse('polls:index'))
        self.assertQuerySetEqual(
                response.context['latest_poll_list'],
                [poll]
                )

    def test_index_view_with_a_future_poll(self):
        """
        Polls with a pub_date in the future should not be displayed on the 
        index page.
        """
        create_poll(question="Future poll.", days=30)
        response = self.client.get(reverse('polls:index'))
        self.assertContains(response, "No polls are available.", status_code=200)
        self.assertQuerySetEqual(response.context['latest_poll_list'], [])

    def test_index_view_with_future_poll_and_past_poll(self):
        """
        Even if both past and future polls exist, only past polls should be 
        displayed.
        """
        poll = create_poll(question="Past poll.", days=-30)
        create_poll(question="Future poll.", days=30)
        response = self.client.get(reverse('polls:index'))
        self.assertQuerySetEqual(
                response.context['latest_poll_list'],
                [poll]
                )

    def test_index_view_with_two_past_polls(self):
        """
        The polls index page may display multiple polls.
        """
        poll1 = create_poll(question="Past poll 1.", days=-30)
        poll2 = create_poll(question="Past poll 2.", days=-5)
        response = self.client.get(reverse('polls:index'))
        self.assertQuerySetEqual(
                response.context['latest_poll_list'],
                [poll2, poll1]
                )


class PollIndexDetailTests(TestCase):
    def test_detail_view_with_a_future_poll(self):
        """
        The details view of a poll with a pub_date in the future should 
        return a 404 not found.
        """
        future_poll = create_poll(question='Future poll.', days=5)
        response = self.client.get(reverse('polls:detail', args=(future_poll.id,)))
        self.assertEqual(response.status_code, 404)

    def test_detail_view_with_a_past_poll(self):
        """
        The detail view of a poll with a pub_date in the past should display 
        the poll's question.
        """
        past_poll = create_poll(question='Past Poll.', days=-5)
        response = self.client.get(reverse('polls:detail', args=(past_poll.id,)))
        self.assertContains(response, past_poll.question, status_code=200)


class SmokeTests(TestCase):
    def test_vote_increments_choice_and_redirects_to_results(self):
        poll = create_poll(question='Smoke poll.', days=-1)
        choice = Choice.objects.create(poll=poll, choice_text='Yes')
        response = self.client.post(reverse('polls:vote', args=(poll.id,)), {'choice': choice.id})
        self.assertRedirects(response, reverse('polls:results', args=(poll.id,)))
        choice.refresh_from_db()
        self.assertEqual(choice.votes, 1)
        response = self.client.get(reverse('polls:results', args=(poll.id,)))
        self.assertContains(response, 'Yes -- 1 vote')

    def test_vote_without_choice_redisplays_form(self):
        poll = create_poll(question='Smoke poll.', days=-1)
        response = self.client.post(reverse('polls:vote', args=(poll.id,)))
        self.assertContains(response, "You didn&#x27;t select a choice.")

    def test_admin_login_page_uses_site_branding(self):
        response = self.client.get(reverse('admin:login'))
        self.assertContains(response, 'gTavern administration')


class VoteTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.poll = create_poll('Best color?', days=-1)
        cls.choice = cls.poll.choice_set.create(choice_text='Blue')
        cls.other_choice = cls.poll.choice_set.create(choice_text='Green')
        cls.vote_url = reverse('polls:vote', args=[cls.poll.pk])
        cls.results_url = reverse('polls:results', args=[cls.poll.pk])

    def test_valid_form_submission_increments_only_selected_choice(self):
        client = Client(enforce_csrf_checks=True)
        detail = client.get(reverse('polls:detail', args=[self.poll.pk]))
        self.assertContains(detail, 'name="csrfmiddlewaretoken"')
        token = client.cookies['csrftoken'].value

        for count in (1, 2):
            response = client.post(
                self.vote_url, {'choice': self.choice.pk, 'csrfmiddlewaretoken': token}
            )
            self.assertRedirects(response, self.results_url)
            self.choice.refresh_from_db()
            self.assertEqual(self.choice.votes, count)

        self.other_choice.refresh_from_db()
        self.assertEqual(self.other_choice.votes, 0)
        self.assertContains(client.get(self.results_url), 'Blue -- 2 votes')

    def test_invalid_submissions_do_not_change_votes(self):
        other_poll = create_poll('Another poll', days=-1)
        foreign_choice = other_poll.choice_set.create(choice_text='Other')
        for data in ({}, {'choice': 'invalid'}, {'choice': foreign_choice.pk}):
            with self.subTest(data=data):
                response = self.client.post(self.vote_url, data)
                self.assertContains(response, escape("You didn't select a choice."))
        for choice in (self.choice, self.other_choice, foreign_choice):
            choice.refresh_from_db()
            self.assertEqual(choice.votes, 0)

    def test_get_cannot_vote(self):
        response = self.client.get(self.vote_url, {'choice': self.choice.pk})
        self.assertEqual(response.status_code, 405)
        self.choice.refresh_from_db()
        self.assertEqual(self.choice.votes, 0)

    def test_post_requires_csrf_token(self):
        client = Client(enforce_csrf_checks=True)
        client.get(reverse('polls:detail', args=[self.poll.pk]))
        response = client.post(self.vote_url, {'choice': self.choice.pk})
        self.assertEqual(response.status_code, 403)
        self.choice.refresh_from_db()
        self.assertEqual(self.choice.votes, 0)

    def test_unpublished_poll_cannot_be_voted_on_or_show_results(self):
        future_poll = create_poll('Future poll', days=1)
        choice = future_poll.choice_set.create(choice_text='Future choice')
        vote_url = reverse('polls:vote', args=[future_poll.pk])
        results_url = reverse('polls:results', args=[future_poll.pk])
        self.assertEqual(self.client.post(vote_url, {'choice': choice.pk}).status_code, 404)
        self.assertEqual(self.client.get(results_url).status_code, 404)
        choice.refresh_from_db()
        self.assertEqual(choice.votes, 0)
