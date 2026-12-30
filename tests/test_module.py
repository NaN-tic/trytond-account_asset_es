
# This file is part of Tryton.  The COPYRIGHT file at the top level of
# this repository contains the full copyright notices and license terms.

from unittest.mock import patch

from trytond.modules.company.tests import CompanyTestMixin
from trytond.pool import Pool
from trytond.tests.test_tryton import (
    DB_NAME, USER, ModuleTestCase, activate_module)
from trytond.transaction import Transaction


class AccountAssetEsTestCase(CompanyTestMixin, ModuleTestCase):
    'Test AccountAssetEs module'
    module = 'account_asset_es'

    @classmethod
    def setUpClass(cls):
        # account_es looks up Spain and its subdivisions during activation.
        with patch.object(cls, 'module', 'country'):
            super().setUpClass()
        with Transaction().start(DB_NAME, USER):
            pool = Pool()
            Country = pool.get('country.country')
            Subdivision = pool.get('country.subdivision')
            spain = Country(name='Spain', code='ES', code3='ESP')
            spain.subdivisions = [
                Subdivision(name='Ceuta', code='ES-CE'),
                Subdivision(name='Melilla', code='ES-ML'),
                Subdivision(name='Canarias', code='ES-CN'),
                ]
            spain.save()
        activate_module(cls.module, lang=cls.language)


del ModuleTestCase
